"""
Capa de Servicio - Service Layer Pattern
Implementa la lógica de negocio
Principio de Responsabilidad Única: Separación entre lógica de negocio y acceso a datos
Principio de Inversión de Dependencias: Depende de abstracciones (repositorios)
"""
from typing import List, Dict, Optional, Any
from datetime import datetime, timedelta
from models import (
    AppointmentCreate, AppointmentUpdate, AppointmentResponse,
    PatientResponse
)
from repository import AppointmentRepository, PatientRepository
import httpx
import os


class AppointmentService:
    """
    Servicio de Citas
    Responsabilidad: Lógica de negocio para gestión de citas
    
    Este servicio implementa:
    - Validación de reglas de negocio
    - Coordinación entre repositorios
    - Comunicación con otros microservicios
    """
    
    def __init__(
        self, 
        appointment_repo: AppointmentRepository,
        patient_repo: PatientRepository
    ):
        """
        Constructor con Inyección de Dependencias
        Principio de Inversión de Dependencias (DIP)
        """
        self.appointment_repo = appointment_repo
        self.patient_repo = patient_repo
        self.notifications_service_url = os.getenv(
            "NOTIFICATIONS_SERVICE_URL", 
            "http://notifications-service:8002"
        )
    
    def create_appointment(self, appointment: AppointmentCreate) -> AppointmentResponse:
        """
        Crear una nueva cita con validaciones de negocio
        
        Validaciones:
        1. Verificar que el paciente existe
        2. Verificar que la fecha no sea en el pasado
        3. Crear la cita
        4. Enviar notificación
        """
        # Validación: Verificar que el paciente existe
        patient = self.patient_repo.get_by_id(appointment.patient_id)
        if not patient:
            raise ValueError(f"Paciente con ID {appointment.patient_id} no encontrado")
        
        # Validación: La fecha debe ser futura
        if appointment.appointment_date < datetime.now():
            raise ValueError("La fecha de la cita debe ser en el futuro")
        
        # Crear la cita
        new_appointment = self.appointment_repo.create(appointment)
        
        # Enviar notificación asíncrona (no bloqueante)
        self._send_notification_async(
            new_appointment.id,
            "appointment_created",
            f"Nueva cita creada para {patient.name} el {appointment.appointment_date.strftime('%Y-%m-%d %H:%M')}"
        )
        
        return new_appointment
    
    def get_appointment_by_id(self, appointment_id: int) -> Optional[AppointmentResponse]:
        """Obtener una cita por ID"""
        return self.appointment_repo.get_by_id(appointment_id)
    
    def get_appointments(
        self, 
        filters: Dict[str, Any] = None, 
        limit: int = 100
    ) -> List[AppointmentResponse]:
        """
        Obtener lista de citas con filtros
        """
        return self.appointment_repo.get_all(filters, limit)
    
    def update_appointment(
        self, 
        appointment_id: int, 
        update_data: AppointmentUpdate
    ) -> Optional[AppointmentResponse]:
        """
        Actualizar una cita con validaciones
        """
        # Verificar que la cita existe
        existing = self.appointment_repo.get_by_id(appointment_id)
        if not existing:
            return None
        
        # Validación: Si se actualiza la fecha, debe ser futura
        if update_data.appointment_date and update_data.appointment_date < datetime.now():
            raise ValueError("La nueva fecha debe ser en el futuro")
        
        # Actualizar
        updated = self.appointment_repo.update(appointment_id, update_data)
        
        # Notificar cambio
        if updated:
            self._send_notification_async(
                appointment_id,
                "appointment_updated",
                f"Cita actualizada. Nuevo estado: {updated.status}"
            )
        
        return updated
    
    def cancel_appointment(self, appointment_id: int) -> bool:
        """
        Cancelar una cita
        Implementa lógica de negocio específica para cancelaciones
        """
        # Verificar que existe
        appointment = self.appointment_repo.get_by_id(appointment_id)
        if not appointment:
            return False
        
        # Regla de negocio: No se pueden cancelar citas ya completadas
        if appointment.status == 'completed':
            raise ValueError("No se puede cancelar una cita ya completada")
        
        # Cancelar
        cancelled = self.appointment_repo.delete(appointment_id)
        
        # Notificar cancelación
        if cancelled:
            self._send_notification_async(
                appointment_id,
                "appointment_cancelled",
                f"La cita ha sido cancelada"
            )
        
        return cancelled
    
    def get_upcoming_appointments(
        self, 
        patient_id: Optional[int] = None, 
        days: int = 7
    ) -> List[AppointmentResponse]:
        """
        Obtener citas próximas
        Útil para recordatorios
        """
        filters = {'status': 'scheduled'}
        if patient_id:
            filters['patient_id'] = patient_id
        
        all_appointments = self.appointment_repo.get_all(filters, limit=1000)
        
        # Filtrar por rango de fechas
        cutoff_date = datetime.now() + timedelta(days=days)
        upcoming = [
            apt for apt in all_appointments 
            if apt.appointment_date <= cutoff_date
        ]
        
        return upcoming
    
    def confirm_appointment(self, appointment_id: int) -> Optional[AppointmentResponse]:
        """
        Confirmar una cita
        Cambia el estado de 'scheduled' a 'confirmed'
        """
        update = AppointmentUpdate(status='confirmed')
        return self.update_appointment(appointment_id, update)
    
    def complete_appointment(self, appointment_id: int, notes: str = None) -> Optional[AppointmentResponse]:
        """
        Marcar una cita como completada
        """
        update = AppointmentUpdate(status='completed', notes=notes)
        return self.update_appointment(appointment_id, update)
    
    def _send_notification_async(
        self, 
        appointment_id: int, 
        notification_type: str, 
        message: str
    ) -> None:
        """
        Enviar notificación al servicio de notificaciones
        Método privado - principio de encapsulación
        No bloquea la ejecución principal
        """
        try:
            # Llamada asíncrona al servicio de notificaciones
            with httpx.Client(timeout=5.0) as client:
                client.post(
                    f"{self.notifications_service_url}/notifications",
                    json={
                        "appointment_id": appointment_id,
                        "notification_type": notification_type,
                        "message": message
                    }
                )
        except Exception as e:
            # Log del error pero no fallar la operación principal
            print(f"Error al enviar notificación: {str(e)}")
            # En producción, usar un sistema de logging apropiado


class PatientService:
    """
    Servicio de Pacientes
    Maneja la lógica de negocio relacionada con pacientes
    """
    
    def __init__(self, patient_repo: PatientRepository):
        self.patient_repo = patient_repo
    
    def register_telegram_user(self, patient_id: int, telegram_id: str) -> bool:
        """
        Registrar el ID de Telegram de un paciente
        Permite la interacción vía bot
        """
        return self.patient_repo.update_telegram_id(patient_id, telegram_id)
    
    def find_or_create_patient_by_telegram(
        self, 
        telegram_id: str, 
        name: str, 
        phone: str
    ) -> PatientResponse:
        """
        Buscar paciente por Telegram ID o crear uno nuevo
        Útil para registro automático desde el bot
        """
        # Buscar existente
        patient = self.patient_repo.get_by_telegram_id(telegram_id)
        
        if patient:
            return patient
        
        # Crear nuevo
        from models import PatientCreate
        new_patient = PatientCreate(
            name=name,
            phone=phone,
            telegram_id=telegram_id
        )
        
        return self.patient_repo.create(new_patient)
