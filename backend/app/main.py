from fastapi import FastAPI

app = FastAPI(
    title="ERP Comercial API",
    version="0.1.0",
    description="API principal del ERP Comercial"
)


@app.get("/")
def root():
    return {
        "mensaje": "Bienvenido al ERP Comercial",
        "version": "0.1.0"
    }


@app.get("/health")
def health():
    return {
        "status": "OK"
    }