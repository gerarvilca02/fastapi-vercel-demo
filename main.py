from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="API de prueba", version="1.0.0")

class Message(BaseModel):
    message: str

@app.get("/")
def home():
    return {"status": "ok", "message": "API funcionando correctamente"}

@app.post("/chat")
def chat(data: Message):
    return {"response": f"Recibí: {data.message}"}
