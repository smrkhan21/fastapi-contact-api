from fastapi import FastAPI
from sqlalchemy import text

from app.database import engine

app = FastAPI(title="Contact API")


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
