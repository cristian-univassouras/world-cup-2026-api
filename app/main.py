from fastapi import FastAPI

from app.routers import selecoes

app = FastAPI(
    title="Copa do Mundo 2026 API",
    description="API REST para gerenciamento de seleções da Copa 2026",
    version="1.0.0",
)

app.include_router(selecoes.router)
