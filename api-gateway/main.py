"""
API Gateway - Punto de entrada único para todos los microservicios
Implementa el patrón Gateway y maneja el enrutamiento a los servicios
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
import httpx
import os
from typing import Optional
from datetime import datetime

app = FastAPI(
    title="API Gateway - Sistema de Citas",
    description="Gateway centralizado para microservicios de gestión de citas",
    version="1.0.0"
)

# Configuración de URLs de servicios
APPOINTMENTS_SERVICE = os.getenv("APPOINTMENTS_SERVICE_URL", "http://appointments-service:8001")
NOTIFICATIONS_SERVICE = os.getenv("NOTIFICATIONS_SERVICE_URL", "http://notifications-service:8002")

# Cliente HTTP con timeout
http_client = httpx.AsyncClient(timeout=30.0)


@app.get("/")
async def root():
    """Endpoint raíz con información del gateway"""
    return {
        "service": "API Gateway",
        "version": "1.0.0",
        "status": "operational",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "appointments": APPOINTMENTS_SERVICE,
            "notifications": NOTIFICATIONS_SERVICE
        }
    }


@app.get("/health")
async def health_check():
    """Health check del gateway y servicios conectados"""
    services_status = {}
    
    # Verificar servicio de citas
    try:
        response = await http_client.get(f"{APPOINTMENTS_SERVICE}/health")
        services_status["appointments"] = "healthy" if response.status_code == 200 else "unhealthy"
    except Exception as e:
        services_status["appointments"] = f"error: {str(e)}"
    
    # Verificar servicio de notificaciones
    try:
        response = await http_client.get(f"{NOTIFICATIONS_SERVICE}/health")
        services_status["notifications"] = "healthy" if response.status_code == 200 else "unhealthy"
    except Exception as e:
        services_status["notifications"] = f"error: {str(e)}"
    
    return {
        "gateway": "healthy",
        "services": services_status,
        "timestamp": datetime.now().isoformat()
    }


# ==================== RUTAS DE CITAS ====================

@app.post("/api/appointments")
async def create_appointment(request: Request):
    """Crear una nueva cita - Delega al servicio de citas"""
    try:
        body = await request.json()
        response = await http_client.post(
            f"{APPOINTMENTS_SERVICE}/appointments",
            json=body
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear cita: {str(e)}")


@app.get("/api/appointments")
async def list_appointments(
    status: Optional[str] = None,
    patient_id: Optional[int] = None,
    limit: int = 100
):
    """Listar citas con filtros opcionales"""
    try:
        params = {"limit": limit}
        if status:
            params["status"] = status
        if patient_id:
            params["patient_id"] = patient_id
        
        response = await http_client.get(
            f"{APPOINTMENTS_SERVICE}/appointments",
            params=params
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar citas: {str(e)}")


@app.get("/api/appointments/{appointment_id}")
async def get_appointment(appointment_id: int):
    """Obtener detalles de una cita específica"""
    try:
        response = await http_client.get(
            f"{APPOINTMENTS_SERVICE}/appointments/{appointment_id}"
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener cita: {str(e)}")


@app.put("/api/appointments/{appointment_id}")
async def update_appointment(appointment_id: int, request: Request):
    """Actualizar una cita existente"""
    try:
        body = await request.json()
        response = await http_client.put(
            f"{APPOINTMENTS_SERVICE}/appointments/{appointment_id}",
            json=body
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al actualizar cita: {str(e)}")


@app.delete("/api/appointments/{appointment_id}")
async def cancel_appointment(appointment_id: int):
    """Cancelar una cita"""
    try:
        response = await http_client.delete(
            f"{APPOINTMENTS_SERVICE}/appointments/{appointment_id}"
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        if e.response.status_code == 404:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al cancelar cita: {str(e)}")


# ==================== RUTAS DE NOTIFICACIONES ====================

@app.post("/api/notifications")
async def send_notification(request: Request):
    """Enviar una notificación"""
    try:
        body = await request.json()
        response = await http_client.post(
            f"{NOTIFICATIONS_SERVICE}/notifications",
            json=body
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al enviar notificación: {str(e)}")


@app.get("/api/notifications/{appointment_id}")
async def get_notifications(appointment_id: int):
    """Obtener notificaciones de una cita"""
    try:
        response = await http_client.get(
            f"{NOTIFICATIONS_SERVICE}/notifications/{appointment_id}"
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener notificaciones: {str(e)}")


# ==================== RUTAS DE PACIENTES ====================

@app.get("/api/patients")
async def list_patients():
    """Listar pacientes"""
    try:
        response = await http_client.get(f"{APPOINTMENTS_SERVICE}/patients")
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar pacientes: {str(e)}")


@app.post("/api/patients")
async def create_patient(request: Request):
    """Crear un nuevo paciente"""
    try:
        body = await request.json()
        response = await http_client.post(
            f"{APPOINTMENTS_SERVICE}/patients",
            json=body
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear paciente: {str(e)}")


# ==================== RUTAS DE DOCTORES ====================

@app.get("/api/doctors")
async def list_doctors():
    """Listar doctores"""
    try:
        response = await http_client.get(f"{APPOINTMENTS_SERVICE}/doctors")
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as e:
        raise HTTPException(status_code=e.response.status_code, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar doctores: {str(e)}")


# Manejador de errores global
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal Server Error",
            "detail": str(exc),
            "path": request.url.path
        }
    )


# Cleanup al cerrar
@app.on_event("shutdown")
async def shutdown_event():
    await http_client.aclose()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
