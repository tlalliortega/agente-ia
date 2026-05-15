from fastapi import FastAPI
from app.agente import responder_pregunta

app = FastAPI(title="Agente IA Personal")

@app.get("/")
def root():
    return {"mensaje": "Agente IA en linea"}

@app.get("/preguntar/")
def preguntar(q: str):
    return responder_pregunta(q)