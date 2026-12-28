from fastapi import FastAPI

app = FastAPI(title="Contact API")


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/")
def home():
    return {"message": "Welcome to contact management api"}
