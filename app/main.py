from fastapi import FastAPI
from sqlalchemy import text

from app.company_router import router as company_router
from app.database import engine
from app.router import router

app = FastAPI(title="Contact API")
app.include_router(router)
app.include_router(company_router)


@app.get("/health/db")
def db_health():
    with engine.connect() as connection:
        connection.execute(text("SELECT 1"))

    return {"status": "ok"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "Welcome to contact management api"}
