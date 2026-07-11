from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.database.init_db import init_db
from app.api.v1.endpoints.users import router as users_router

app.include_router(users_router)



@asynccontextmanager
async def lifespan(app: FastAPI):

    print("Inicializando Base de Datos...")

    init_db()

    yield

    print("Finalizando API...")


app = FastAPI(
    title="ImpulsoERP",
    version="0.1.0",
    lifespan=lifespan,
)

@app.get("/")
def root():
    return {
        "mensaje": "ImpulsoERP funcionando",
        "version": "0.1.0"
    }