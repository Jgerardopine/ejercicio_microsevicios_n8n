"""
Servicio de Citas - Microservicio con Arquitectura SOLID
Implementa los principios SOLID y patrones de diseño
"""
from fastapi import FastAPI, HTTPException, Depends
from datetime import datetime
from typing import List, Optional
from models import (
    AppointmentCreate, AppointmentUpdate, AppointmentResponse,
    PatientCreate, PatientResponse,
    DoctorResponse
)
from repository import AppointmentRepository, PatientRepository, DoctorRepository
from service import AppointmentService
from database import get_db_connection, Database
import os

app = FastAPI(
    title="Servicio de Citas",
    description="Microservicio para gestión de citas médicas",
    version="1.0.0"
)

# Inicializar base de datos
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://admin:admin123@postgres:5432/appointments")
db = Database(DATABASE_URL)


# Dependency Injection - Principio de Inversión de Dependencias (DIP)
def get_appointment_service() -> AppointmentService:
    """Factory para crear instancia del servicio de citas"""
    connection = get_db_connection()
    appointment_repo = AppointmentRepository(connection)
    patient_repo = PatientRepository(connection)
    return AppointmentService(appointment_repo, patient_repo)


@app.get("/")
def root():
    """Endpoint raíz"""
    return {
        "service": "Appointments Service",
        "version": "1.0.0",
        "status": "operational",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/health")
def health_check():
    """Health check"""
    try:
        # Verificar conexión a base de datos
        conn = get_db_connection()
        conn.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}


# ==================== ENDPOINTS DE CITAS ====================

@app.post("/appointments", response_model=AppointmentResponse, status_code=201)
def create_appointment(
    appointment: AppointmentCreate,
    service: AppointmentService = Depends(get_appointment_service)
):
    """
    Crear una nueva cita
    Aplica el principio de Responsabilidad Única (SRP)
    """
    try:
        result = service.create_appointment(appointment)
        return result
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear cita: {str(e)}")


@app.get("/appointments", response_model=List[AppointmentResponse])
def list_appointments(
    status: Optional[str] = None,
    patient_id: Optional[int] = None,
    limit: int = 100,
    service: AppointmentService = Depends(get_appointment_service)
):
    """
    Listar citas con filtros opcionales
    """
    try:
        filters = {}
        if status:
            filters['status'] = status
        if patient_id:
            filters['patient_id'] = patient_id
        
        appointments = service.get_appointments(filters, limit)
        return appointments
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar citas: {str(e)}")


@app.get("/appointments/{appointment_id}", response_model=AppointmentResponse)
def get_appointment(
    appointment_id: int,
    service: AppointmentService = Depends(get_appointment_service)
):
    """
    Obtener una cita por ID
    """
    try:
        appointment = service.get_appointment_by_id(appointment_id)
        if not appointment:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        return appointment
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener cita: {str(e)}")


@app.put("/appointments/{appointment_id}", response_model=AppointmentResponse)
def update_appointment(
    appointment_id: int,
    appointment_update: AppointmentUpdate,
    service: AppointmentService = Depends(get_appointment_service)
):
    """
    Actualizar una cita existente
    """
    try:
        updated = service.update_appointment(appointment_id, appointment_update)
        if not updated:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        return updated
    except HTTPException:
        raise
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al actualizar cita: {str(e)}")


@app.delete("/appointments/{appointment_id}")
def cancel_appointment(
    appointment_id: int,
    service: AppointmentService = Depends(get_appointment_service)
):
    """
    Cancelar una cita (soft delete - cambiar estado a 'cancelled')
    """
    try:
        cancelled = service.cancel_appointment(appointment_id)
        if not cancelled:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        return {"message": "Cita cancelada exitosamente", "appointment_id": appointment_id}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al cancelar cita: {str(e)}")


# ==================== ENDPOINTS DE PACIENTES ====================

@app.get("/patients", response_model=List[PatientResponse])
def list_patients():
    """Listar todos los pacientes"""
    try:
        conn = get_db_connection()
        patient_repo = PatientRepository(conn)
        patients = patient_repo.get_all()
        conn.close()
        return patients
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar pacientes: {str(e)}")


@app.get("/patients/{patient_id}", response_model=PatientResponse)
def get_patient(patient_id: int):
    """Obtener un paciente por ID"""
    try:
        conn = get_db_connection()
        patient_repo = PatientRepository(conn)
        patient = patient_repo.get_by_id(patient_id)
        conn.close()
        
        if not patient:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")
        return patient
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener paciente: {str(e)}")


@app.post("/patients", response_model=PatientResponse, status_code=201)
def create_patient(patient: PatientCreate):
    """Crear un nuevo paciente"""
    try:
        conn = get_db_connection()
        patient_repo = PatientRepository(conn)
        new_patient = patient_repo.create(patient)
        conn.close()
        return new_patient
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al crear paciente: {str(e)}")


@app.get("/patients/telegram/{telegram_id}", response_model=PatientResponse)
def get_patient_by_telegram(telegram_id: str):
    """Obtener paciente por ID de Telegram"""
    try:
        conn = get_db_connection()
        patient_repo = PatientRepository(conn)
        patient = patient_repo.get_by_telegram_id(telegram_id)
        conn.close()
        
        if not patient:
            raise HTTPException(status_code=404, detail="Paciente no encontrado")
        return patient
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al buscar paciente: {str(e)}")


# ==================== ENDPOINTS DE DOCTORES ====================

@app.get("/doctors", response_model=List[DoctorResponse])
def list_doctors():
    """Listar todos los doctores"""
    try:
        conn = get_db_connection()
        doctor_repo = DoctorRepository(conn)
        doctors = doctor_repo.get_all()
        conn.close()
        return doctors
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al listar doctores: {str(e)}")


@app.get("/doctors/{doctor_id}", response_model=DoctorResponse)
def get_doctor(doctor_id: int):
    """Obtener un doctor por ID"""
    try:
        conn = get_db_connection()
        doctor_repo = DoctorRepository(conn)
        doctor = doctor_repo.get_by_id(doctor_id)
        conn.close()
        
        if not doctor:
            raise HTTPException(status_code=404, detail="Doctor no encontrado")
        return doctor
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al obtener doctor: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8001)
