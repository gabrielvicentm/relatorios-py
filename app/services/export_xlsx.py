from io import BytesIO

import pandas as pd

from app.services.export_csv import VIAGENS_EXPORT_COLUMNS


def exportar_viagens_xlsx(items: list[dict]) -> bytes:
    linhas = [
        {header: _normalize_value(item.get(key)) for key, header in VIAGENS_EXPORT_COLUMNS}
        for item in items
    ]

    dataframe = pd.DataFrame(linhas, columns=[header for _, header in VIAGENS_EXPORT_COLUMNS])
    output = BytesIO()

    with pd.ExcelWriter(output, engine="xlsxwriter") as writer:
        dataframe.to_excel(writer, index=False, sheet_name="Viagens")

        worksheet = writer.sheets["Viagens"]
        for idx, column_name in enumerate(dataframe.columns):
            column_values = dataframe[column_name].astype(str).tolist()
            max_width = max([len(column_name), *[len(value) for value in column_values]], default=len(column_name))
            worksheet.set_column(idx, idx, min(max_width + 2, 40))

    output.seek(0)
    return output.getvalue()


def _normalize_value(value):
    if value is None:
        return ""

    return str(value)
