"""
Gestión de Conexión a Base de Datos
Implementa el patrón Singleton para la conexión
"""
import psycopg2
from psycopg2.extras import RealDictCursor
import os
from typing import Optional


class Database:
    """
    Clase Singleton para gestionar la conexión a la base de datos
    Principio de Responsabilidad Única: Solo maneja la conexión
    """
    _instance: Optional['Database'] = None
    _connection = None
    
    def __new__(cls, database_url: str = None):
        if cls._instance is None:
            cls._instance = super(Database, cls).__new__(cls)
            cls._instance.database_url = database_url or os.getenv(
                "DATABASE_URL", 
                "postgresql://admin:admin123@postgres:5432/appointments"
            )
        return cls._instance
    
    def get_connection(self):
        """
        Obtiene una conexión a la base de datos
        Crea una nueva si no existe o si la anterior está cerrada
        """
        if self._connection is None or self._connection.closed:
            self._connection = psycopg2.connect(
                self.database_url,
                cursor_factory=RealDictCursor
            )
        return self._connection
    
    def close_connection(self):
        """Cierra la conexión a la base de datos"""
        if self._connection and not self._connection.closed:
            self._connection.close()
            self._connection = None


# Función helper para obtener conexión (Dependency Injection)
def get_db_connection():
    """
    Función factory para obtener una conexión a la base de datos
    Facilita la inyección de dependencias
    """
    db = Database()
    return db.get_connection()
