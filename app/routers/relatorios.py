from fastapi import APIRouter, Query
from fastapi.responses import Response

from app.services.export_csv import exportar_viagens_csv
from app.services.export_xlsx import exportar_viagens_xlsx
from app.services.relatorios_service import listar_relatorio_viagens

router = APIRouter(prefix="/relatorios", tags=["relatorios"])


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
