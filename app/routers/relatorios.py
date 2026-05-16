from fastapi import APIRouter, Query
from fastapi.responses import Response

from app.services.export_csv import exportar_relatorio_csv, exportar_viagens_csv
from app.services.export_xlsx import exportar_folha_pagamento_xlsx, exportar_relatorio_operacional_xlsx, exportar_viagens_xlsx
from app.services.relatorios_service import (
    listar_relatorio_combustivel,
    listar_relatorio_custos,
    listar_relatorio_desempenho,
    listar_relatorio_folha_pagamento,
    listar_relatorio_lucro_por_viagem,
    listar_relatorio_manutencoes,
    listar_relatorio_viagens,
)

router = APIRouter(prefix="/relatorios", tags=["relatorios"])


def _build_operational_filters(
    data_de: str | None,
    data_ate: str | None,
    motorista_id: str | None,
    veiculo_id: str | None,
    cliente_id: str | None,
) -> dict:
    return {
        "data_de": data_de,
        "data_ate": data_ate,
        "motorista_id": motorista_id,
        "veiculo_id": veiculo_id,
        "cliente_id": cliente_id,
    }


def _build_operational_response(filename: str, report_key: str, relatorio: dict) -> Response:
    xlsx_content = exportar_relatorio_operacional_xlsx(report_key, relatorio)
    return Response(
        content=xlsx_content,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


def _build_operational_csv_response(filename: str, report_key: str, relatorio: dict) -> Response:
    csv_content = exportar_relatorio_csv(report_key, relatorio["items"])
    return Response(
        content=csv_content,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@router.get("/viagens")
def relatorio_viagens(
    data_saida_de: str | None = Query(default=None),
    data_saida_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
):
    filtros = {
        "data_saida_de": data_saida_de,
        "data_saida_ate": data_saida_ate,
        "motorista_id": motorista_id,
        "veiculo_id": veiculo_id,
        "cliente_id": cliente_id,
        "status": status,
    }

    data = listar_relatorio_viagens(filtros)
    return {
        "items": data,
        "total": len(data),
    }


@router.get("/viagens/csv")
def relatorio_viagens_csv(
    data_saida_de: str | None = Query(default=None),
    data_saida_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
):
    filtros = {
        "data_saida_de": data_saida_de,
        "data_saida_ate": data_saida_ate,
        "motorista_id": motorista_id,
        "veiculo_id": veiculo_id,
        "cliente_id": cliente_id,
        "status": status,
    }

    csv_content = exportar_viagens_csv(listar_relatorio_viagens(filtros))
    return Response(
        content=csv_content,
        media_type="text/csv; charset=utf-8",
        headers={"Content-Disposition": 'attachment; filename="relatorio_viagens.csv"'},
    )


@router.get("/viagens/xlsx")
def relatorio_viagens_xlsx(
    data_saida_de: str | None = Query(default=None),
    data_saida_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
    status: str | None = Query(default=None),
):
    filtros = {
        "data_saida_de": data_saida_de,
        "data_saida_ate": data_saida_ate,
        "motorista_id": motorista_id,
        "veiculo_id": veiculo_id,
        "cliente_id": cliente_id,
        "status": status,
    }

    xlsx_content = exportar_viagens_xlsx(listar_relatorio_viagens(filtros))
    return Response(
        content=xlsx_content,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": 'attachment; filename="relatorio_viagens.xlsx"'},
    )


@router.get("/folha-pagamento")
def relatorio_folha_pagamento(
    competencia: str | None = Query(default=None),
    search: str | None = Query(default=None),
    status_funcionario: str | None = Query(default=None),
    status_folha: str | None = Query(default=None),
):
    return listar_relatorio_folha_pagamento(
        {
            "competencia": competencia,
            "search": search,
            "status_funcionario": status_funcionario,
            "status_folha": status_folha,
        }
    )


@router.get("/folha-pagamento/xlsx")
def relatorio_folha_pagamento_xlsx(
    competencia: str | None = Query(default=None),
    search: str | None = Query(default=None),
    status_funcionario: str | None = Query(default=None),
    status_folha: str | None = Query(default=None),
):
    relatorio = listar_relatorio_folha_pagamento(
        {
            "competencia": competencia,
            "search": search,
            "status_funcionario": status_funcionario,
            "status_folha": status_folha,
        }
    )
    competencia_label = relatorio["resumo"].get("competencia", "competencia")
    xlsx_content = exportar_folha_pagamento_xlsx(relatorio)
    return Response(
        content=xlsx_content,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="relatorio_folha_pagamento_{competencia_label}.xlsx"'},
    )


@router.get("/combustivel")
def relatorio_combustivel(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    return listar_relatorio_combustivel(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))


@router.get("/combustivel/csv")
def relatorio_combustivel_csv(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_combustivel(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_csv_response("relatorio_combustivel.csv", "combustivel", relatorio)


@router.get("/combustivel/xlsx")
def relatorio_combustivel_xlsx(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_combustivel(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_response("relatorio_combustivel.xlsx", "combustivel", relatorio)


@router.get("/manutencoes")
def relatorio_manutencoes(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
):
    return listar_relatorio_manutencoes(_build_operational_filters(data_de, data_ate, None, veiculo_id, None))


@router.get("/manutencoes/csv")
def relatorio_manutencoes_csv(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_manutencoes(_build_operational_filters(data_de, data_ate, None, veiculo_id, None))
    return _build_operational_csv_response("relatorio_manutencoes.csv", "manutencoes", relatorio)


@router.get("/manutencoes/xlsx")
def relatorio_manutencoes_xlsx(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_manutencoes(_build_operational_filters(data_de, data_ate, None, veiculo_id, None))
    return _build_operational_response("relatorio_manutencoes.xlsx", "manutencoes", relatorio)


@router.get("/custos")
def relatorio_custos(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    return listar_relatorio_custos(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))


@router.get("/custos/csv")
def relatorio_custos_csv(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_custos(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_csv_response("relatorio_custos_operacionais.csv", "custos", relatorio)


@router.get("/custos/xlsx")
def relatorio_custos_xlsx(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_custos(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_response("relatorio_custos_operacionais.xlsx", "custos", relatorio)


@router.get("/desempenho")
def relatorio_desempenho(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    return listar_relatorio_desempenho(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))


@router.get("/desempenho/csv")
def relatorio_desempenho_csv(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_desempenho(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_csv_response("relatorio_desempenho.csv", "desempenho", relatorio)


@router.get("/desempenho/xlsx")
def relatorio_desempenho_xlsx(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_desempenho(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_response("relatorio_desempenho.xlsx", "desempenho", relatorio)


@router.get("/lucro-por-viagem")
def relatorio_lucro_por_viagem(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    return listar_relatorio_lucro_por_viagem(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))


@router.get("/lucro-por-viagem/csv")
def relatorio_lucro_por_viagem_csv(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_lucro_por_viagem(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_csv_response("relatorio_lucro_por_viagem.csv", "lucro-por-viagem", relatorio)


@router.get("/lucro-por-viagem/xlsx")
def relatorio_lucro_por_viagem_xlsx(
    data_de: str | None = Query(default=None),
    data_ate: str | None = Query(default=None),
    motorista_id: str | None = Query(default=None),
    veiculo_id: str | None = Query(default=None),
    cliente_id: str | None = Query(default=None),
):
    relatorio = listar_relatorio_lucro_por_viagem(_build_operational_filters(data_de, data_ate, motorista_id, veiculo_id, cliente_id))
    return _build_operational_response("relatorio_lucro_por_viagem.xlsx", "lucro-por-viagem", relatorio)
