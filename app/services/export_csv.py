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


def exportar_viagens_csv(items: list[dict]) -> str:
    output = StringIO()
    writer = csv.writer(output)

    writer.writerow([header for _, header in VIAGENS_EXPORT_COLUMNS])

    for item in items:
        writer.writerow([_normalize_value(item.get(key)) for key, _ in VIAGENS_EXPORT_COLUMNS])

    return output.getvalue()


def _normalize_value(value):
    if value is None:
        return ""

    return str(value)
