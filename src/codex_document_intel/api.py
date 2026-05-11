from fastapi import FastAPI
from .parser import parse_document

app = FastAPI(title="Codex Document Intel API", version="1.0.0")

@app.get("/health")
def health():
    return {"status": "ok", "engine": "Codex"}

@app.get("/api/v1/parse")
def parse(filepath: str):
    return parse_document(filepath)
