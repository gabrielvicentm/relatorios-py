from app.db import pool
from app.queries.viagens import LISTAR_RELATORIO_VIAGENS


def listar_relatorio_viagens(filtros: dict) -> list[dict]:
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute(LISTAR_RELATORIO_VIAGENS, filtros)
            colunas = [desc.name for desc in cur.description]
            linhas = cur.fetchall()

    return [dict(zip(colunas, linha)) for linha in linhas]

