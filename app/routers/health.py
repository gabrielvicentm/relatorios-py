from fastapi import APIRouter
from app.db import pool

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
def healthcheck():
    with pool.connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT 1;")
            result = cur.fetchone()

    return {
        "status": "ok",
        "database": result[0] == 1,
    }
