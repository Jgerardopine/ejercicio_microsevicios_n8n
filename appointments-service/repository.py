"""
Repositorios - Patrón Repository
Implementa la abstracción del acceso a datos
Principio de Responsabilidad Única: Cada repositorio maneja una entidad
Principio de Inversión de Dependencias: Usa abstracciones, no implementaciones concretas
"""
from typing import List, Dict, Optional, Any
from datetime import datetime
from models import (
    AppointmentCreate, AppointmentUpdate, AppointmentResponse,
    PatientCreate, PatientResponse,
    DoctorResponse
)


class BaseRepository:
    """
    Repositorio base con operaciones comunes
    Principio DRY (Don't Repeat Yourself)
    """
    def __init__(self, connection):
        self.conn = connection
    
    def _execute_query(self, query: str, params: tuple = None) -> List[Dict]:
        """Ejecuta una consulta y retorna los resultados"""
        with self.conn.cursor() as cursor:
            cursor.execute(query, params)
            if cursor.description:  # Si hay resultados
                return cursor.fetchall()
            self.conn.commit()
            return []
    
    def _execute_one(self, query: str, params: tuple = None) -> Optional[Dict]:
        """Ejecuta una consulta y retorna un solo resultado"""
        with self.conn.cursor() as cursor:
            cursor.execute(query, params)
            result = cursor.fetchone()
            self.conn.commit()
            return result


class AppointmentRepository(BaseRepository):
    """
    Repositorio de Citas
    Responsabilidad: Acceso a datos de citas en la base de datos
    """
    
    def create(self, appointment: AppointmentCreate) -> AppointmentResponse:
        """Crear una nueva cita"""
        query = """
            INSERT INTO appointments (patient_id, doctor_id, appointment_date, reason, notes, status)
            VALUES (%s, %s, %s, %s, %s, 'scheduled')
            RETURNING id, patient_id, doctor_id, appointment_date, status, reason, notes, 
                      created_at, updated_at
        """
        result = self._execute_one(
            query,
            (
                appointment.patient_id,
                appointment.doctor_id,
                appointment.appointment_date,
                appointment.reason,
                appointment.notes
            )
        )
        return AppointmentResponse(**result)
    
    def get_by_id(self, appointment_id: int) -> Optional[AppointmentResponse]:
        """Obtener una cita por ID"""
        query = """
            SELECT id, patient_id, doctor_id, appointment_date, status, reason, notes,
                   created_at, updated_at
            FROM appointments
            WHERE id = %s
        """
        result = self._execute_one(query, (appointment_id,))
        return AppointmentResponse(**result) if result else None
    
    def get_all(self, filters: Dict[str, Any] = None, limit: int = 100) -> List[AppointmentResponse]:
        """Obtener todas las citas con filtros opcionales"""
        query = """
            SELECT id, patient_id, doctor_id, appointment_date, status, reason, notes,
                   created_at, updated_at
            FROM appointments
            WHERE 1=1
        """
        params = []
        
        if filters:
            if 'status' in filters:
                query += " AND status = %s"
                params.append(filters['status'])
            if 'patient_id' in filters:
                query += " AND patient_id = %s"
                params.append(filters['patient_id'])
            if 'doctor_id' in filters:
                query += " AND doctor_id = %s"
                params.append(filters['doctor_id'])
        
        query += " ORDER BY appointment_date DESC LIMIT %s"
        params.append(limit)
        
        results = self._execute_query(query, tuple(params))
        return [AppointmentResponse(**row) for row in results]
    
    def update(self, appointment_id: int, update_data: AppointmentUpdate) -> Optional[AppointmentResponse]:
        """Actualizar una cita"""
        # Construir query dinámicamente solo con campos proporcionados
        fields = []
        params = []
        
        if update_data.appointment_date is not None:
            fields.append("appointment_date = %s")
            params.append(update_data.appointment_date)
        
        if update_data.status is not None:
            fields.append("status = %s")
            params.append(update_data.status)
        
        if update_data.reason is not None:
            fields.append("reason = %s")
            params.append(update_data.reason)
        
        if update_data.notes is not None:
            fields.append("notes = %s")
            params.append(update_data.notes)
        
        if not fields:
            return self.get_by_id(appointment_id)
        
        fields.append("updated_at = CURRENT_TIMESTAMP")
        params.append(appointment_id)
        
        query = f"""
            UPDATE appointments
            SET {', '.join(fields)}
            WHERE id = %s
            RETURNING id, patient_id, doctor_id, appointment_date, status, reason, notes,
                      created_at, updated_at
        """
        
        result = self._execute_one(query, tuple(params))
        return AppointmentResponse(**result) if result else None
    
    def delete(self, appointment_id: int) -> bool:
        """Cancelar una cita (soft delete)"""
        query = """
            UPDATE appointments
            SET status = 'cancelled', updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            RETURNING id
        """
        result = self._execute_one(query, (appointment_id,))
        return result is not None
    
    def get_full_info(self, appointment_id: int) -> Optional[Dict]:
        """Obtener información completa de una cita con paciente y doctor"""
        query = """
            SELECT * FROM appointments_full
            WHERE id = %s
        """
        return self._execute_one(query, (appointment_id,))


class PatientRepository(BaseRepository):
    """
    Repositorio de Pacientes
    Responsabilidad: Acceso a datos de pacientes
    """
    
    def create(self, patient: PatientCreate) -> PatientResponse:
        """Crear un nuevo paciente"""
        query = """
            INSERT INTO patients (name, email, phone, telegram_id)
            VALUES (%s, %s, %s, %s)
            RETURNING id, name, email, phone, telegram_id, created_at, updated_at
        """
        result = self._execute_one(
            query,
            (patient.name, patient.email, patient.phone, patient.telegram_id)
        )
        return PatientResponse(**result)
    
    def get_by_id(self, patient_id: int) -> Optional[PatientResponse]:
        """Obtener un paciente por ID"""
        query = """
            SELECT id, name, email, phone, telegram_id, created_at, updated_at
            FROM patients
            WHERE id = %s
        """
        result = self._execute_one(query, (patient_id,))
        return PatientResponse(**result) if result else None
    
    def get_by_telegram_id(self, telegram_id: str) -> Optional[PatientResponse]:
        """Obtener un paciente por su Telegram ID"""
        query = """
            SELECT id, name, email, phone, telegram_id, created_at, updated_at
            FROM patients
            WHERE telegram_id = %s
        """
        result = self._execute_one(query, (telegram_id,))
        return PatientResponse(**result) if result else None
    
    def get_all(self) -> List[PatientResponse]:
        """Obtener todos los pacientes"""
        query = """
            SELECT id, name, email, phone, telegram_id, created_at, updated_at
            FROM patients
            ORDER BY name
        """
        results = self._execute_query(query)
        return [PatientResponse(**row) for row in results]
    
    def update_telegram_id(self, patient_id: int, telegram_id: str) -> bool:
        """Actualizar el Telegram ID de un paciente"""
        query = """
            UPDATE patients
            SET telegram_id = %s, updated_at = CURRENT_TIMESTAMP
            WHERE id = %s
            RETURNING id
        """
        result = self._execute_one(query, (telegram_id, patient_id))
        return result is not None


class DoctorRepository(BaseRepository):
    """
    Repositorio de Doctores
    Responsabilidad: Acceso a datos de doctores
    """
    
    def get_by_id(self, doctor_id: int) -> Optional[DoctorResponse]:
        """Obtener un doctor por ID"""
        query = """
            SELECT id, name, specialty, email, phone, created_at, updated_at
            FROM doctors
            WHERE id = %s
        """
        result = self._execute_one(query, (doctor_id,))
        return DoctorResponse(**result) if result else None
    
    def get_all(self) -> List[DoctorResponse]:
        """Obtener todos los doctores"""
        query = """
            SELECT id, name, specialty, email, phone, created_at, updated_at
            FROM doctors
            ORDER BY name
        """
        results = self._execute_query(query)
        return [DoctorResponse(**row) for row in results]
    
    def get_by_specialty(self, specialty: str) -> List[DoctorResponse]:
        """Obtener doctores por especialidad"""
        query = """
            SELECT id, name, specialty, email, phone, created_at, updated_at
            FROM doctors
            WHERE specialty ILIKE %s
            ORDER BY name
        """
        results = self._execute_query(query, (f"%{specialty}%",))
        return [DoctorResponse(**row) for row in results]
