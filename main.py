from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from typing import Dict

app = FastAPI(title="Centro de Control - Hospital Virtual")

class UbicacionGPS(BaseModel):
    latitud: float
    longitud: float

class MedicionPaciente(BaseModel):
    paciente_id: str
    enfermedad: str
    medidas: Dict[str, float]
    ubicacion: UbicacionGPS
    timestamp: datetime

@app.post("/api/mediciones")
async def registrar_medicion(medicion: MedicionPaciente):
    return {"status": "success", "data": medicion}