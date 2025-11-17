"""
Servicio de Notificaciones
Responsabilidad: Gestionar el envío y registro de notificaciones
Principio de Responsabilidad Única
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import psycopg2
from psycopg2.extras import RealDictCursor
import os

app = FastAPI(
    title="Servicio de Notificaciones",
    description="Microservicio para gestión de notificaciones",
    version="1.0.0"
)

# Configuración de base de datos
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://admin:admin123@postgres:5432/appointments")


def get_db_connection():
    """Obtener conexión a la base de datos"""
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)


# ==================== MODELOS ====================

class NotificationCreate(BaseModel):
    """Modelo para crear una notificación"""
    appointment_id: int = Field(..., description="ID de la cita")
    notification_type: str = Field(..., description="Tipo de notificación")
    message: str = Field(..., min_length=1, description="Mensaje de la notificación")


class NotificationResponse(BaseModel):
    """Modelo de respuesta de notificación"""
    id: int
    appointment_id: int
    notification_type: str
    message: str
    sent_at: datetime
    status: str

    class Config:
        from_attributes = True


# ==================== ENDPOINTS ====================

@app.get("/")
def root():
    """Endpoint raíz"""
    return {
        "service": "Notifications Service",
        "version": "1.0.0",
        "status": "operational",
        "timestamp": datetime.now().isoformat()
    }


@app.get("/health")
def health_check():
    """Health check"""
    try:
        conn = get_db_connection()
        conn.close()
        return {"status": "healthy", "database": "connected"}
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}


@app.post("/notifications", response_model=NotificationResponse, status_code=201)
def create_notification(notification: NotificationCreate):
    """
    Crear y registrar una nueva notificación
    
    En un sistema real, aquí se enviaría el mensaje por email, SMS, push, etc.
    Por ahora, solo registramos en la base de datos
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Insertar notificación
        query = """
            INSERT INTO notifications (appointment_id, notification_type, message, status)
            VALUES (%s, %s, %s, 'sent')
            RETURNING id, appointment_id, notification_type, message, sent_at, status
        """
        
        cursor.execute(query, (
            notification.appointment_id,
            notification.notification_type,
            notification.message
        ))
        
        result = cursor.fetchone()
        conn.commit()
        cursor.close()
        conn.close()
        
        # Simular envío de notificación
        print(f"📧 Notificación enviada: {notification.message}")
        
        return NotificationResponse(**result)
        
    except Exception as e:
        raise HTTPException(
            status_code=500, 
            detail=f"Error al crear notificación: {str(e)}"
        )


@app.get("/notifications/{appointment_id}", response_model=List[NotificationResponse])
def get_notifications_by_appointment(appointment_id: int):
    """
    Obtener todas las notificaciones de una cita
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT id, appointment_id, notification_type, message, sent_at, status
            FROM notifications
            WHERE appointment_id = %s
            ORDER BY sent_at DESC
        """
        
        cursor.execute(query, (appointment_id,))
        results = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return [NotificationResponse(**row) for row in results]
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al obtener notificaciones: {str(e)}"
        )


@app.get("/notifications", response_model=List[NotificationResponse])
def list_all_notifications(limit: int = 100):
    """
    Listar todas las notificaciones (con límite)
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT id, appointment_id, notification_type, message, sent_at, status
            FROM notifications
            ORDER BY sent_at DESC
            LIMIT %s
        """
        
        cursor.execute(query, (limit,))
        results = cursor.fetchall()
        
        cursor.close()
        conn.close()
        
        return [NotificationResponse(**row) for row in results]
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al listar notificaciones: {str(e)}"
        )


@app.post("/notifications/send-reminder/{appointment_id}")
def send_appointment_reminder(appointment_id: int):
    """
    Enviar recordatorio de cita
    Función especializada para recordatorios
    """
    try:
        # Primero obtener información de la cita
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT a.id, a.appointment_date, p.name as patient_name, d.name as doctor_name
            FROM appointments a
            JOIN patients p ON a.patient_id = p.id
            JOIN doctors d ON a.doctor_id = d.id
            WHERE a.id = %s
        """
        
        cursor.execute(query, (appointment_id,))
        appointment = cursor.fetchone()
        
        if not appointment:
            raise HTTPException(status_code=404, detail="Cita no encontrada")
        
        # Crear mensaje de recordatorio
        message = f"Recordatorio: {appointment['patient_name']} tiene cita con {appointment['doctor_name']} el {appointment['appointment_date']}"
        
        # Registrar notificación
        insert_query = """
            INSERT INTO notifications (appointment_id, notification_type, message, status)
            VALUES (%s, 'reminder', %s, 'sent')
            RETURNING id
        """
        
        cursor.execute(insert_query, (appointment_id, message))
        result = cursor.fetchone()
        
        conn.commit()
        cursor.close()
        conn.close()
        
        print(f"⏰ Recordatorio enviado: {message}")
        
        return {
            "message": "Recordatorio enviado exitosamente",
            "notification_id": result['id'],
            "appointment_id": appointment_id
        }
        
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al enviar recordatorio: {str(e)}"
        )


@app.get("/stats")
def get_notification_stats():
    """
    Obtener estadísticas de notificaciones
    """
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        query = """
            SELECT 
                notification_type,
                status,
                COUNT(*) as count
            FROM notifications
            GROUP BY notification_type, status
            ORDER BY notification_type, status
        """
        
        cursor.execute(query)
        results = cursor.fetchall()
        
        # Estadísticas totales
        total_query = "SELECT COUNT(*) as total FROM notifications"
        cursor.execute(total_query)
        total = cursor.fetchone()['total']
        
        cursor.close()
        conn.close()
        
        return {
            "total_notifications": total,
            "by_type_and_status": results,
            "timestamp": datetime.now().isoformat()
        }
        
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error al obtener estadísticas: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8002)
