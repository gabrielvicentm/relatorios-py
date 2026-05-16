import csv
from io import StringIO


VIAGENS_EXPORT_COLUMNS = [
    ("id", "ID"),
    ("motorista_id", "Motorista ID"),
    ("motorista_nome", "Motorista"),
    ("veiculo_id", "Veiculo ID"),
    ("veiculo_placa", "Placa"),
    ("cliente_id", "Cliente ID"),
    ("cliente_nome", "Cliente"),
    ("origem_cidade", "Origem Cidade"),
    ("origem_uf", "Origem UF"),
    ("destino_cidade", "Destino Cidade"),
    ("destino_uf", "Destino UF"),
    ("data_saida", "Data Saida"),
    ("data_chegada_prevista", "Data Chegada Prevista"),
    ("data_chegada_real", "Data Chegada Real"),
    ("distancia_km", "Distancia KM"),
    ("valor_frete", "Valor Frete"),
    ("km_inicial", "KM Inicial"),
    ("km_final", "KM Final"),
    ("status", "Status"),
]

COMBUSTIVEL_EXPORT_COLUMNS = [
    ("id", "ID"),
    ("viagem_id", "Viagem ID"),
    ("veiculo_id", "Veiculo ID"),
    ("veiculo_placa", "Placa"),
    ("veiculo_modelo", "Modelo"),
    ("motorista_id", "Motorista ID"),
    ("motorista_nome", "Motorista"),
    ("cliente_id", "Cliente ID"),
    ("cliente_nome", "Cliente"),
    ("registrado_em", "Registrado Em"),
    ("tipo_combustivel", "Tipo Combustivel"),
    ("km_atual", "KM Atual"),
    ("litros", "Litros"),
    ("valor_por_litro", "Valor por Litro"),
    ("valor_total", "Valor Total"),
    ("fornecedor", "Fornecedor"),
    ("origem", "Origem"),
    ("destino", "Destino"),
    ("status_viagem", "Status Viagem"),
]

MANUTENCOES_EXPORT_COLUMNS = [
    ("id", "ID"),
    ("veiculo_id", "Veiculo ID"),
    ("veiculo_placa", "Placa"),
    ("veiculo_modelo", "Modelo"),
    ("tipo", "Tipo"),
    ("status", "Status"),
    ("descricao", "Descricao"),
    ("oficina", "Oficina"),
    ("km_na_manutencao", "KM na Manutencao"),
    ("km_proxima_manutencao", "KM Proxima Manutencao"),
    ("custo", "Custo"),
    ("data_agendada", "Data Agendada"),
    ("data_conclusao", "Data Conclusao"),
    ("data_referencia", "Data Referencia"),
    ("observacoes", "Observacoes"),
]

CUSTOS_EXPORT_COLUMNS = [
    ("veiculo_id", "Veiculo ID"),
    ("veiculo_placa", "Placa"),
    ("veiculo_modelo", "Modelo"),
    ("total_viagens", "Total Viagens"),
    ("viagens_concluidas", "Viagens Concluidas"),
    ("total_motoristas", "Total Motoristas"),
    ("total_clientes", "Total Clientes"),
    ("total_km", "Total KM"),
    ("total_frete", "Total Frete"),
    ("custo_combustivel", "Custo Combustivel"),
    ("custo_manutencao", "Custo Manutencao"),
    ("custo_total", "Custo Total"),
    ("custo_medio_por_viagem", "Custo Medio por Viagem"),
    ("lucro_operacional", "Lucro Operacional"),
]

DESEMPENHO_EXPORT_COLUMNS = [
    ("motorista_id", "Motorista ID"),
    ("motorista_nome", "Motorista"),
    ("total_viagens", "Total Viagens"),
    ("viagens_concluidas", "Viagens Concluidas"),
    ("viagens_canceladas", "Viagens Canceladas"),
    ("total_veiculos", "Total Veiculos"),
    ("total_clientes", "Total Clientes"),
    ("total_km", "Total KM"),
    ("total_frete", "Total Frete"),
    ("custo_combustivel", "Custo Combustivel"),
    ("total_litros", "Total Litros"),
    ("consumo_km_por_litro", "Consumo KM por Litro"),
    ("frete_medio_por_viagem", "Frete Medio por Viagem"),
    ("lucro_medio_por_viagem", "Lucro Medio por Viagem"),
    ("lucro_total", "Lucro Total"),
]

LUCRO_POR_VIAGEM_EXPORT_COLUMNS = [
    ("id", "Viagem ID"),
    ("data_saida", "Data Saida"),
    ("status", "Status"),
    ("motorista_id", "Motorista ID"),
    ("motorista_nome", "Motorista"),
    ("veiculo_id", "Veiculo ID"),
    ("veiculo_placa", "Placa"),
    ("veiculo_modelo", "Modelo"),
    ("cliente_id", "Cliente ID"),
    ("cliente_nome", "Cliente"),
    ("origem_cidade", "Origem Cidade"),
    ("origem_uf", "Origem UF"),
    ("destino_cidade", "Destino Cidade"),
    ("destino_uf", "Destino UF"),
    ("km_percorridos", "KM Percorridos"),
    ("valor_frete", "Valor Frete"),
    ("custo_combustivel", "Custo Combustivel"),
    ("litros_consumidos", "Litros Consumidos"),
    ("custo_manutencao_rateado", "Custo Manutencao Rateado"),
    ("custo_total", "Custo Total"),
    ("lucro_viagem", "Lucro Viagem"),
    ("margem_lucro_percentual", "Margem Lucro Percentual"),
]

REPORT_EXPORT_COLUMNS = {
    "combustivel": COMBUSTIVEL_EXPORT_COLUMNS,
    "manutencoes": MANUTENCOES_EXPORT_COLUMNS,
    "custos": CUSTOS_EXPORT_COLUMNS,
    "desempenho": DESEMPENHO_EXPORT_COLUMNS,
    "lucro-por-viagem": LUCRO_POR_VIAGEM_EXPORT_COLUMNS,
}


def exportar_viagens_csv(items: list[dict]) -> str:
    return _exportar_csv(items, VIAGENS_EXPORT_COLUMNS)


def exportar_relatorio_csv(report_key: str, items: list[dict]) -> str:
    return _exportar_csv(items, REPORT_EXPORT_COLUMNS[report_key])


def _exportar_csv(items: list[dict], columns: list[tuple[str, str]]) -> str:
    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([header for _, header in columns])

    for item in items:
        writer.writerow([_normalize_value(item.get(key)) for key, _ in columns])

    return output.getvalue()


def _normalize_value(value):
    if value is None:
        return ""

    return str(value)
