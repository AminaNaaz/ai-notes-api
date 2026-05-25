from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Welcome to AI Notes API"}


@app.get("/health")
def health():
    return {"status": "ok"}

