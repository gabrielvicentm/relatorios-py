from io import BytesIO

import pandas as pd

from app.services.export_csv import (
    COMBUSTIVEL_EXPORT_COLUMNS,
    CUSTOS_EXPORT_COLUMNS,
    DESEMPENHO_EXPORT_COLUMNS,
    LUCRO_POR_VIAGEM_EXPORT_COLUMNS,
    MANUTENCOES_EXPORT_COLUMNS,
    VIAGENS_EXPORT_COLUMNS,
)

FOLHA_EXPORT_COLUMNS = [
    ("competencia", "Competencia"),
    ("funcionario_id", "Funcionario ID"),
    ("nome", "Funcionario"),
    ("cargo", "Cargo"),
    ("setor", "Setor"),
    ("tipo_contrato", "Tipo Contrato"),
    ("tipo_pagamento", "Tipo Pagamento"),
    ("status_funcionario", "Status Funcionario"),
    ("is_motorista", "Motorista"),
    ("registro_existente", "Folha Salva"),
    ("status_folha", "Status Folha"),
    ("data_admissao", "Data Admissao"),
    ("data_demissao", "Data Demissao"),
    ("email", "E-mail"),
    ("telefone", "Telefone"),
    ("banco", "Banco"),
    ("agencia", "Agencia"),
    ("conta", "Conta"),
    ("tipo_conta", "Tipo Conta"),
    ("chave_pix", "Chave PIX"),
    ("salario_base_snapshot", "Salario Base Snapshot"),
    ("valor_hora_extra_snapshot", "Valor Hora Extra Snapshot"),
    ("vale_alimentacao_snapshot", "Vale Alimentacao"),
    ("outros_descontos_snapshot", "Descontos Fixos"),
    ("dias_faltas", "Dias Faltas"),
    ("dias_atestado", "Dias Atestado"),
    ("dias_ferias", "Dias Ferias"),
    ("dias_afastamento", "Dias Afastamento"),
    ("horas_extras_50", "Horas Extras 50%"),
    ("horas_extras_100", "Horas Extras 100%"),
    ("horas_adicional_noturno", "Horas Adicional Noturno"),
    ("bonus", "Bonus"),
    ("comissoes", "Comissoes"),
    ("outros_proventos", "Outros Proventos"),
    ("adiantamentos", "Adiantamentos"),
    ("desconto_inss", "Desconto INSS"),
    ("desconto_irrf", "Desconto IRRF"),
    ("desconto_vale_transporte", "Desconto Vale Transporte"),
    ("descontos_manuais", "Descontos Manuais"),
    ("salario_base", "Salario Base"),
    ("valor_dia", "Valor Dia"),
    ("valor_hora", "Valor Hora"),
    ("valor_hora_extra_50", "Valor Horas Extras 50%"),
    ("valor_hora_extra_100", "Valor Horas Extras 100%"),
    ("valor_adicional_noturno", "Valor Adicional Noturno"),
    ("valor_ferias", "Valor Ferias"),
    ("terco_ferias", "Terco de Ferias"),
    ("desconto_faltas", "Desconto Faltas"),
    ("desconto_afastamento", "Desconto Afastamento"),
    ("desconto_ferias", "Desconto Ferias"),
    ("total_proventos", "Total Proventos"),
    ("total_descontos", "Total Descontos"),
    ("salario_liquido", "Salario Liquido"),
    ("pago_em", "Pago Em"),
    ("folha_criada_em", "Folha Criada Em"),
    ("folha_atualizada_em", "Folha Atualizada Em"),
    ("observacoes_folha", "Observacoes"),
]

FOLHA_CURRENCY_HEADERS = {
    "Salario Base Snapshot",
    "Valor Hora Extra Snapshot",
    "Vale Alimentacao",
    "Descontos Fixos",
    "Bonus",
    "Comissoes",
    "Outros Proventos",
    "Adiantamentos",
    "Desconto INSS",
    "Desconto IRRF",
    "Desconto Vale Transporte",
    "Descontos Manuais",
    "Salario Base",
    "Valor Dia",
    "Valor Hora",
    "Valor Horas Extras 50%",
    "Valor Horas Extras 100%",
    "Valor Adicional Noturno",
    "Valor Ferias",
    "Terco de Ferias",
    "Desconto Faltas",
    "Desconto Afastamento",
    "Desconto Ferias",
    "Total Proventos",
    "Total Descontos",
    "Salario Liquido",
}

FOLHA_INTEGER_HEADERS = {
    "Dias Faltas",
    "Dias Atestado",
    "Dias Ferias",
    "Dias Afastamento",
    "Total Funcionarios",
    "Folhas com Registro",
    "Folhas Abertas",
    "Folhas Fechadas",
    "Folhas Pagas",
    "Quantidade",
}

GENERIC_REPORT_COLUMNS = {
    "combustivel": COMBUSTIVEL_EXPORT_COLUMNS,
    "manutencoes": MANUTENCOES_EXPORT_COLUMNS,
    "custos": CUSTOS_EXPORT_COLUMNS,
    "desempenho": DESEMPENHO_EXPORT_COLUMNS,
    "lucro-por-viagem": LUCRO_POR_VIAGEM_EXPORT_COLUMNS,
}

GENERIC_SHEET_NAMES = {
    "combustivel": "Combustivel",
    "manutencoes": "Manutencoes",
    "custos": "Custos",
    "desempenho": "Desempenho",
    "lucro-por-viagem": "Lucro por viagem",
}

GENERIC_CURRENCY_HEADERS = {
    "Valor por Litro",
    "Valor Total",
    "Custo",
    "Total Frete",
    "Custo Combustivel",
    "Custo Manutencao",
    "Custo Total",
    "Custo Medio por Viagem",
    "Lucro Operacional",
    "Frete Medio por Viagem",
    "Lucro Medio por Viagem",
    "Lucro Total",
    "Valor Frete",
    "Custo Manutencao Rateado",
    "Lucro Viagem",
}

GENERIC_INTEGER_HEADERS = {
    "Total Viagens",
    "Viagens Concluidas",
    "Viagens Canceladas",
    "Total Motoristas",
    "Total Clientes",
    "Total Veiculos",
    "Total Abastecimentos",
    "Total Manutencoes",
    "Agendadas",
    "Concluidas",
}

GENERIC_DECIMAL_HEADERS = {
    "KM Atual",
    "Litros",
    "KM na Manutencao",
    "KM Proxima Manutencao",
    "Total KM",
    "Total Litros",
    "Consumo KM por Litro",
    "KM Percorridos",
    "Litros Consumidos",
    "Margem Lucro Percentual",
}


def exportar_viagens_xlsx(items: list[dict]) -> bytes:
    linhas = [
        {header: _normalize_value(item.get(key)) for key, header in VIAGENS_EXPORT_COLUMNS}
        for item in items
    ]

    dataframe = pd.DataFrame(linhas, columns=[header for _, header in VIAGENS_EXPORT_COLUMNS])
    output = BytesIO()

    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        dataframe.to_excel(writer, index=False, sheet_name="Viagens")
        _format_dataframe_worksheet(writer, "Viagens", dataframe)

    output.seek(0)
    return output.getvalue()


def exportar_relatorio_operacional_xlsx(report_key: str, relatorio: dict) -> bytes:
    columns = GENERIC_REPORT_COLUMNS[report_key]
    sheet_name = GENERIC_SHEET_NAMES[report_key]
    items = relatorio.get("items", [])
    resumo = relatorio.get("resumo", {})
    output = BytesIO()

    detalhado = pd.DataFrame(
        [{header: item.get(key) for key, header in columns} for item in items],
        columns=[header for _, header in columns],
    )
    resumo_df = pd.DataFrame([(key, value) for key, value in resumo.items()], columns=["Indicador", "Valor"])

    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        resumo_df.to_excel(writer, index=False, sheet_name="Resumo")
        detalhado.to_excel(writer, index=False, sheet_name=sheet_name)
        _format_dataframe_worksheet(writer, "Resumo", resumo_df, autofilter=True)
        _format_dataframe_worksheet(writer, sheet_name, detalhado, freeze_panes=(1, 0), autofilter=True)

    output.seek(0)
    return output.getvalue()


def exportar_folha_pagamento_xlsx(relatorio: dict) -> bytes:
    items = relatorio.get("items", [])
    resumo = relatorio.get("resumo", {})
    output = BytesIO()

    detalhado = pd.DataFrame(
        [
            {header: item.get(key) for key, header in FOLHA_EXPORT_COLUMNS}
            for item in items
        ],
        columns=[header for _, header in FOLHA_EXPORT_COLUMNS],
    )

    visao_geral = pd.DataFrame(
        [
            ("Competencia", resumo.get("competencia", "")),
            ("Total Funcionarios", resumo.get("total_funcionarios", 0)),
            ("Folhas com Registro", resumo.get("folhas_com_registro", 0)),
            ("Folhas Abertas", resumo.get("folhas_abertas", 0)),
            ("Folhas Fechadas", resumo.get("folhas_fechadas", 0)),
            ("Folhas Pagas", resumo.get("folhas_pagas", 0)),
            ("Salario Base Total", resumo.get("salario_base_total", 0)),
            ("Total Proventos", resumo.get("total_proventos", 0)),
            ("Total Descontos", resumo.get("total_descontos", 0)),
            ("Salario Liquido Total", resumo.get("salario_liquido_total", 0)),
        ],
        columns=["Indicador", "Valor"],
    )

    status_df = pd.DataFrame(
        [
            ("Aberta", sum(1 for item in items if item.get("status_folha") == "aberta")),
            ("Fechada", sum(1 for item in items if item.get("status_folha") == "fechada")),
            ("Paga", sum(1 for item in items if item.get("status_folha") == "paga")),
        ],
        columns=["Status Folha", "Quantidade"],
    )

    setor_df = pd.DataFrame(
        [
            {
                "Setor": setor,
                "Quantidade": len(setor_items),
                "Total Proventos": round(sum(float(item.get("total_proventos") or 0) for item in setor_items), 2),
                "Total Descontos": round(sum(float(item.get("total_descontos") or 0) for item in setor_items), 2),
                "Salario Liquido": round(sum(float(item.get("salario_liquido") or 0) for item in setor_items), 2),
            }
            for setor, setor_items in sorted(_group_items_by_setor(items).items(), key=lambda row: row[0].lower())
        ],
        columns=["Setor", "Quantidade", "Total Proventos", "Total Descontos", "Salario Liquido"],
    )

    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        visao_geral.to_excel(writer, index=False, sheet_name="Resumo", startrow=1)
        status_df.to_excel(writer, index=False, sheet_name="Resumo", startrow=len(visao_geral) + 5)
        setor_df.to_excel(writer, index=False, sheet_name="Resumo", startrow=len(visao_geral) + len(status_df) + 9)
        detalhado.to_excel(writer, index=False, sheet_name="Folha detalhada")

        resumo_sheet = writer.sheets["Resumo"]
        book = writer.book
        title_format = book.add_format({"bold": True, "font_size": 12})
        resumo_sheet.write(0, 0, "Resumo geral", title_format)
        resumo_sheet.write(len(visao_geral) + 4, 0, "Distribuicao por status da folha", title_format)
        resumo_sheet.write(len(visao_geral) + len(status_df) + 8, 0, "Totais por setor", title_format)

        _format_dataframe_worksheet(writer, "Resumo", None)
        _format_dataframe_worksheet(writer, "Folha detalhada", detalhado, freeze_panes=(1, 0), autofilter=True)

    output.seek(0)
    return output.getvalue()


def _normalize_value(value):
    if value is None:
        return ""

    return str(value)


def _group_items_by_setor(items: list[dict]) -> dict[str, list[dict]]:
    grouped: dict[str, list[dict]] = {}
    for item in items:
        setor = str(item.get("setor") or "Nao informado")
        grouped.setdefault(setor, []).append(item)
    return grouped


def _format_dataframe_worksheet(writer, sheet_name: str, dataframe: pd.DataFrame | None, freeze_panes: tuple[int, int] | None = None, autofilter: bool = False):
    worksheet = writer.sheets[sheet_name]
    book = writer.book

    header_format = book.add_format({"bold": True, "bg_color": "#DCE6F1", "border": 1})
    currency_format = book.add_format({"num_format": 'R$ #,##0.00'})
    integer_format = book.add_format({"num_format": "0"})
    default_format = book.add_format({"text_wrap": False})

    if freeze_panes:
        worksheet.freeze_panes(*freeze_panes)

    if dataframe is None:
        worksheet.set_column(0, 10, 22)
        return

    for idx, column_name in enumerate(dataframe.columns):
        worksheet.write(0, idx, column_name, header_format)
        column_values = dataframe[column_name].astype(str).tolist()
        max_width = max([len(column_name), *[len(value) for value in column_values]], default=len(column_name))
        column_format = default_format

        if column_name in FOLHA_CURRENCY_HEADERS:
            column_format = currency_format
        elif column_name in FOLHA_INTEGER_HEADERS:
            column_format = integer_format
        elif column_name in GENERIC_CURRENCY_HEADERS:
            column_format = currency_format
        elif column_name in GENERIC_INTEGER_HEADERS:
            column_format = integer_format
        elif column_name in GENERIC_DECIMAL_HEADERS:
            column_format = book.add_format({"num_format": "0.00"})

        worksheet.set_column(idx, idx, min(max_width + 2, 36), column_format)

    if autofilter and not dataframe.empty:
        worksheet.autofilter(0, 0, len(dataframe), len(dataframe.columns) - 1)
