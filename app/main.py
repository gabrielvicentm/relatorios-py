from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import settings
from app.db import pool
from app.routers.health import router as health_router
from app.routers.relatorios import router as relatorios_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    pool.open()
    try:
        yield
    finally:
        pool.close()


app = FastAPI(
    title=settings.APP_NAME,
    lifespan=lifespan,
)

app.include_router(health_router)
app.include_router(relatorios_router)


@app.get("/")
def root():
    return {"message": "Servico de relatorios online"}
