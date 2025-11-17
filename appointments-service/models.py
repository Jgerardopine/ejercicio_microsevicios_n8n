"""
Modelos de Datos - Principio de Responsabilidad Única (SRP)
Cada modelo tiene una única responsabilidad: definir la estructura de datos
"""
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime


# ==================== MODELOS DE CITAS ====================

class AppointmentBase(BaseModel):
    """Modelo base de cita"""
    patient_id: int = Field(..., description="ID del paciente")
    doctor_id: int = Field(..., description="ID del doctor")
    appointment_date: datetime = Field(..., description="Fecha y hora de la cita")
    reason: Optional[str] = Field(None, description="Motivo de la consulta")
    notes: Optional[str] = Field(None, description="Notas adicionales")


class AppointmentCreate(AppointmentBase):
    """Modelo para crear una cita"""
    pass


class AppointmentUpdate(BaseModel):
    """Modelo para actualizar una cita - Campos opcionales"""
    appointment_date: Optional[datetime] = None
    status: Optional[str] = Field(None, pattern='^(scheduled|confirmed|cancelled|completed)$')
    reason: Optional[str] = None
    notes: Optional[str] = None


class AppointmentResponse(AppointmentBase):
    """Modelo de respuesta de cita"""
    id: int
    status: str
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class AppointmentFull(AppointmentResponse):
    """Modelo completo con información de paciente y doctor"""
    patient_name: str
    patient_phone: str
    doctor_name: str
    doctor_specialty: str


# ==================== MODELOS DE PACIENTES ====================

class PatientBase(BaseModel):
    """Modelo base de paciente"""
    name: str = Field(..., min_length=2, max_length=200)
    phone: str = Field(..., pattern=r'^\+?[\d\s\-()]+$')
    email: Optional[EmailStr] = None
    telegram_id: Optional[str] = None


class PatientCreate(PatientBase):
    """Modelo para crear un paciente"""
    pass


class PatientUpdate(BaseModel):
    """Modelo para actualizar un paciente"""
    name: Optional[str] = Field(None, min_length=2, max_length=200)
    phone: Optional[str] = Field(None, pattern=r'^\+?[\d\s\-()]+$')
    email: Optional[EmailStr] = None
    telegram_id: Optional[str] = None


class PatientResponse(PatientBase):
    """Modelo de respuesta de paciente"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ==================== MODELOS DE DOCTORES ====================

class DoctorBase(BaseModel):
    """Modelo base de doctor"""
    name: str = Field(..., min_length=2, max_length=200)
    specialty: str = Field(..., min_length=2, max_length=100)
    phone: Optional[str] = Field(None, pattern=r'^\+?[\d\s\-()]+$')
    email: Optional[EmailStr] = None


class DoctorCreate(DoctorBase):
    """Modelo para crear un doctor"""
    pass


class DoctorResponse(DoctorBase):
    """Modelo de respuesta de doctor"""
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


# ==================== MODELOS DE NOTIFICACIONES ====================

class NotificationBase(BaseModel):
    """Modelo base de notificación"""
    appointment_id: int
    notification_type: str = Field(..., description="Tipo de notificación")
    message: str = Field(..., min_length=1)


class NotificationCreate(NotificationBase):
    """Modelo para crear una notificación"""
    pass


class NotificationResponse(NotificationBase):
    """Modelo de respuesta de notificación"""
    id: int
    sent_at: datetime
    status: str

    class Config:
        from_attributes = True
