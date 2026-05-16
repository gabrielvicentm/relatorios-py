from __future__ import annotations

from datetime import UTC, date, datetime
from decimal import Decimal
from math import isfinite

from app.db import pool
from app.queries.combustivel import LISTAR_RELATORIO_COMBUSTIVEL
from app.queries.custos import LISTAR_RELATORIO_CUSTOS
from app.queries.desempenho import LISTAR_RELATORIO_DESEMPENHO
from app.queries.folha_pagamento import LISTAR_RELATORIO_FOLHA_PAGAMENTO
from app.queries.lucro_por_viagem import LISTAR_RELATORIO_LUCRO_POR_VIAGEM
from app.queries.manutencoes import LISTAR_RELATORIO_MANUTENCOES
from app.queries.viagens import LISTAR_RELATORIO_VIAGENS


def listar_relatorio_viagens(filtros: dict) -> list[dict]:
    query_filters = {
        "data_saida_de": _normalize_optional_value(filtros.get("data_saida_de")),
        "data_saida_ate": _normalize_optional_value(filtros.get("data_saida_ate")),
        "motorista_id": _normalize_optional_value(filtros.get("motorista_id")),
        "veiculo_id": _normalize_optional_value(filtros.get("veiculo_id")),
        "cliente_id": _normalize_optional_value(filtros.get("cliente_id")),
        "status": _normalize_optional_value(filtros.get("status")),
    }

    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(LISTAR_RELATORIO_VIAGENS, query_filters)
            colunas = [desc.name for desc in cur.description]
            linhas = cur.fetchall()

    return [_serialize_row(dict(zip(colunas, linha))) for linha in linhas]


def listar_relatorio_folha_pagamento(filtros: dict) -> dict:
    competencia = _parse_competencia(filtros.get("competencia"))
    query_filters = {
        "competencia": competencia,
        "search": (filtros.get("search") or "").strip(),
        "status_funcionario": (filtros.get("status_funcionario") or "").strip().lower(),
        "status_folha": (filtros.get("status_folha") or "").strip().lower(),
    }

    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(LISTAR_RELATORIO_FOLHA_PAGAMENTO, query_filters)
            colunas = [desc.name for desc in cur.description]
            linhas = cur.fetchall()

    competencia_label = competencia.strftime("%Y-%m")
    items: list[dict] = []

    for linha in linhas:
        item = dict(zip(colunas, linha))
        item["competencia"] = competencia_label
        item.update(_calcular_folha_pagamento(item))
        items.append(_serialize_row(item))

    return {
        "items": items,
        "total": len(items),
        "resumo": _montar_resumo_folha(items, competencia_label),
    }


def listar_relatorio_combustivel(filtros: dict) -> dict:
    items = _listar_relatorio_generico(LISTAR_RELATORIO_COMBUSTIVEL, _build_operational_filters(filtros))
    return {
        "items": items,
        "total": len(items),
        "resumo": {
            "total_abastecimentos": len(items),
            "total_litros": _round_money(sum(_to_float(item.get("litros")) for item in items)),
            "custo_total": _round_money(sum(_to_float(item.get("valor_total")) for item in items)),
            "ticket_medio": _round_money(sum(_to_float(item.get("valor_total")) for item in items) / len(items)) if items else 0,
        },
    }


def listar_relatorio_manutencoes(filtros: dict) -> dict:
    items = _listar_relatorio_generico(LISTAR_RELATORIO_MANUTENCOES, _build_operational_filters(filtros))
    return {
        "items": items,
        "total": len(items),
        "resumo": {
            "total_manutencoes": len(items),
            "custo_total": _round_money(sum(_to_float(item.get("custo")) for item in items)),
            "agendadas": sum(1 for item in items if item.get("status") == "agendada"),
            "concluidas": sum(1 for item in items if item.get("status") == "concluida"),
        },
    }


def listar_relatorio_custos(filtros: dict) -> dict:
    items = _listar_relatorio_generico(LISTAR_RELATORIO_CUSTOS, _build_operational_filters(filtros))
    return {
        "items": items,
        "total": len(items),
        "resumo": {
            "total_veiculos": len(items),
            "total_viagens": sum(_to_int(item.get("total_viagens")) for item in items),
            "total_frete": _round_money(sum(_to_float(item.get("total_frete")) for item in items)),
            "custo_total": _round_money(sum(_to_float(item.get("custo_total")) for item in items)),
            "lucro_operacional": _round_money(sum(_to_float(item.get("lucro_operacional")) for item in items)),
        },
    }


def listar_relatorio_desempenho(filtros: dict) -> dict:
    items = _listar_relatorio_generico(LISTAR_RELATORIO_DESEMPENHO, _build_operational_filters(filtros))
    return {
        "items": items,
        "total": len(items),
        "resumo": {
            "total_motoristas": len(items),
            "total_viagens": sum(_to_int(item.get("total_viagens")) for item in items),
            "total_km": _round_money(sum(_to_float(item.get("total_km")) for item in items)),
            "total_frete": _round_money(sum(_to_float(item.get("total_frete")) for item in items)),
            "lucro_total": _round_money(sum(_to_float(item.get("lucro_total")) for item in items)),
        },
    }


def listar_relatorio_lucro_por_viagem(filtros: dict) -> dict:
    items = _listar_relatorio_generico(LISTAR_RELATORIO_LUCRO_POR_VIAGEM, _build_operational_filters(filtros))
    return {
        "items": items,
        "total": len(items),
        "resumo": {
            "total_viagens": len(items),
            "frete_total": _round_money(sum(_to_float(item.get("valor_frete")) for item in items)),
            "custo_total": _round_money(sum(_to_float(item.get("custo_total")) for item in items)),
            "lucro_total": _round_money(sum(_to_float(item.get("lucro_viagem")) for item in items)),
            "margem_media": _round_money(sum(_to_float(item.get("margem_lucro_percentual")) for item in items) / len(items)) if items else 0,
        },
    }


def _parse_competencia(value: str | None) -> date:
    raw = (value or "").strip()
    if not raw:
        now = datetime.now(UTC)
        return date(now.year, now.month, 1)

    parsed = datetime.strptime(raw, "%Y-%m")
    return date(parsed.year, parsed.month, 1)


def _build_operational_filters(filtros: dict) -> dict:
    return {
        "data_de": _normalize_optional_value(filtros.get("data_de")),
        "data_ate": _normalize_optional_value(filtros.get("data_ate")),
        "motorista_id": _normalize_optional_value(filtros.get("motorista_id")),
        "veiculo_id": _normalize_optional_value(filtros.get("veiculo_id")),
        "cliente_id": _normalize_optional_value(filtros.get("cliente_id")),
    }


def _normalize_optional_value(value):
    if value is None:
        return None

    if isinstance(value, str):
        normalized = value.strip()
        return normalized or None

    return value


def _listar_relatorio_generico(query: str, filtros: dict) -> list[dict]:
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(query, filtros)
            colunas = [desc.name for desc in cur.description]
            linhas = cur.fetchall()

    return [_serialize_row(dict(zip(colunas, linha))) for linha in linhas]


def _calcular_folha_pagamento(item: dict) -> dict:
    salario_base = _to_float(item.get("salario_base_snapshot"))
    valor_dia = salario_base / 30
    valor_hora = salario_base / 220

    valor_hora_extra_50_unit = _to_float(item.get("valor_hora_extra_snapshot"))
    if valor_hora_extra_50_unit <= 0:
        valor_hora_extra_50_unit = valor_hora * 1.5

    valor_hora_extra_100_unit = valor_hora * 2
    valor_adicional_noturno_unit = valor_hora * 0.2

    desconto_faltas = valor_dia * _to_int(item.get("dias_faltas"))
    desconto_afastamento = valor_dia * _to_int(item.get("dias_afastamento"))
    desconto_ferias = valor_dia * _to_int(item.get("dias_ferias"))

    valor_ferias = desconto_ferias
    terco_ferias = valor_ferias / 3
    valor_hora_extra_50 = _to_float(item.get("horas_extras_50")) * valor_hora_extra_50_unit
    valor_hora_extra_100 = _to_float(item.get("horas_extras_100")) * valor_hora_extra_100_unit
    valor_adicional_noturno = _to_float(item.get("horas_adicional_noturno")) * valor_adicional_noturno_unit

    total_proventos = (
        salario_base
        + valor_ferias
        + terco_ferias
        + valor_hora_extra_50
        + valor_hora_extra_100
        + valor_adicional_noturno
        + _to_float(item.get("vale_alimentacao_snapshot"))
        + _to_float(item.get("bonus"))
        + _to_float(item.get("comissoes"))
        + _to_float(item.get("outros_proventos"))
    )

    total_descontos = (
        desconto_faltas
        + desconto_afastamento
        + desconto_ferias
        + _to_float(item.get("outros_descontos_snapshot"))
        + _to_float(item.get("adiantamentos"))
        + _to_float(item.get("desconto_inss"))
        + _to_float(item.get("desconto_irrf"))
        + _to_float(item.get("desconto_vale_transporte"))
        + _to_float(item.get("descontos_manuais"))
    )

    return {
        "salario_base": _round_money(salario_base),
        "valor_dia": _round_money(valor_dia),
        "valor_hora": _round_money(valor_hora),
        "valor_hora_extra_50": _round_money(valor_hora_extra_50),
        "valor_hora_extra_100": _round_money(valor_hora_extra_100),
        "valor_adicional_noturno": _round_money(valor_adicional_noturno),
        "valor_ferias": _round_money(valor_ferias),
        "terco_ferias": _round_money(terco_ferias),
        "desconto_faltas": _round_money(desconto_faltas),
        "desconto_afastamento": _round_money(desconto_afastamento),
        "desconto_ferias": _round_money(desconto_ferias),
        "total_proventos": _round_money(total_proventos),
        "total_descontos": _round_money(total_descontos),
        "salario_liquido": _round_money(total_proventos - total_descontos),
    }


def _montar_resumo_folha(items: list[dict], competencia: str) -> dict:
    return {
        "competencia": competencia,
        "total_funcionarios": len(items),
        "folhas_com_registro": sum(1 for item in items if item.get("registro_existente")),
        "folhas_abertas": sum(1 for item in items if item.get("status_folha") == "aberta"),
        "folhas_fechadas": sum(1 for item in items if item.get("status_folha") == "fechada"),
        "folhas_pagas": sum(1 for item in items if item.get("status_folha") == "paga"),
        "salario_base_total": _round_money(sum(_to_float(item.get("salario_base")) for item in items)),
        "total_proventos": _round_money(sum(_to_float(item.get("total_proventos")) for item in items)),
        "total_descontos": _round_money(sum(_to_float(item.get("total_descontos")) for item in items)),
        "salario_liquido_total": _round_money(sum(_to_float(item.get("salario_liquido")) for item in items)),
    }


def _serialize_row(row: dict) -> dict:
    serialized: dict = {}
    for key, value in row.items():
        if isinstance(value, Decimal):
            serialized[key] = float(value)
        elif isinstance(value, datetime):
            serialized[key] = value.isoformat()
        elif isinstance(value, date):
            serialized[key] = value.isoformat()
        else:
            serialized[key] = value

    return serialized


def _to_float(value) -> float:
    if value is None:
        return 0.0

    if isinstance(value, bool):
        return float(value)

    if isinstance(value, Decimal):
        return float(value)

    if isinstance(value, (int, float)):
        number = float(value)
        return number if isfinite(number) else 0.0

    try:
        return float(value)
    except (TypeError, ValueError):
        return 0.0


def _to_int(value) -> int:
    if value is None:
        return 0

    if isinstance(value, bool):
        return int(value)

    if isinstance(value, Decimal):
        return int(value)

    if isinstance(value, int):
        return value

    try:
        return int(float(value))
    except (TypeError, ValueError):
        return 0


def _round_money(value: float) -> float:
    return round(value + 1e-9, 2)
