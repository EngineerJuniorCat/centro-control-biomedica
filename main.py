from fastapi import FastAPI
from pydantic import BaseModel
from datetime import datetime
from typing import Dict, List

app = FastAPI(title="Centro de Control - Hospital Virtual")

# Almacenamiento temporal en memoria mientras el servidor esté activo
historial_mediciones: List[dict] = []

class UbicacionGPS(BaseModel):
    latitud: float
    longitud: float

class MedicionPaciente(BaseModel):
    paciente_id: str
    enfermedad: str
    medidas: Dict[str, float]
    ubicacion: UbicacionGPS
    timestamp: datetime

@app.get("/")
async def inicio():
    return {
        "estado": "online",
        "servicio": "Centro de Control - Hospital Virtual",
        "total_registrados": len(historial_mediciones),
        "documentacion": "/docs"
    }

@app.post("/api/mediciones")
async def registrar_medicion(medicion: MedicionPaciente):
    alerta = False
    mensaje_alerta = "Valores dentro del rango normal."

    # Motor de reglas y alarmas
    if medicion.enfermedad.lower() == "hipertension":
        presion_sistolica = medicion.medidas.get("presion_sistolica", 0)
        if presion_sistolica >= 140:
            alerta = True
            mensaje_alerta = "ALERTA CRÍTICA: Presión sistólica elevada (>=140). Se requiere atención remota."

    registro = {
        "paciente_id": medicion.paciente_id,
        "enfermedad": medicion.enfermedad,
        "medidas": medicion.medidas,
        "ubicacion": medicion.ubicacion.model_dump(),
        "timestamp": medicion.timestamp.isoformat(),
        "alerta_generada": alerta,
        "mensaje_sistema": mensaje_alerta
    }

    historial_mediciones.append(registro)

    return {
        "status": "success",
        "alerta_generada": alerta,
        "mensaje_sistema": mensaje_alerta,
        "datos_recibidos": medicion
    }

@app.get("/api/mediciones")
async def listar_mediciones():
    return {
        "total": len(historial_mediciones),
        "registros": historial_mediciones
    }
