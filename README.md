# Sistema de Gestión de Citas con Microservicios

## 🎓 Proyecto Educativo - Arquitectura de Software

Este proyecto es un material de clase completo para enseñar arquitectura de microservicios con Docker, N8N y Telegram.

## 📋 Descripción del Proyecto

Sistema de gestión de citas médicas implementado con arquitectura de microservicios, aplicando principios SOLID y patrones de diseño. Incluye integración con Telegram mediante N8N para gestión de citas por mensajes de voz o texto.

## 🏗️ Arquitectura

El sistema está compuesto por:

### Microservicios:
- **API Gateway** (Puerto 8000): Punto de entrada único
- **Servicio de Citas** (Puerto 8001): Gestión de citas, pacientes y doctores
- **Servicio de Notificaciones** (Puerto 8002): Envío y registro de notificaciones

### Infraestructura:
- **PostgreSQL** (Puerto 5432): Base de datos relacional
- **pgAdmin** (Puerto 5050): Administración de base de datos
- **N8N** (Puerto 5678): Automatización y orquestación con Telegram

## 🎯 Principios SOLID Implementados

### 1. Single Responsibility Principle (SRP)
- Cada microservicio tiene una responsabilidad única
- Separación clara entre modelos, repositorios y servicios

### 2. Open/Closed Principle (OCP)
- Sistema abierto a extensión (nuevos servicios, nuevos endpoints)
- Cerrado a modificación (interfaces estables)

### 3. Liskov Substitution Principle (LSP)
- Los repositorios pueden ser sustituidos sin afectar el comportamiento

### 4. Interface Segregation Principle (ISP)
- Interfaces específicas por dominio de negocio

### 5. Dependency Inversion Principle (DIP)
- Inyección de dependencias en servicios
- Dependencia de abstracciones, no de implementaciones concretas

## 🛠️ Patrones de Diseño

- **Repository Pattern**: Abstracción del acceso a datos
- **Service Layer Pattern**: Lógica de negocio separada
- **Gateway Pattern**: Punto de entrada único
- **Dependency Injection**: Desacoplamiento de componentes
- **Factory Pattern**: Creación de instancias de servicio

## 📁 Estructura del Proyecto

```
microservices-class/
├── api-gateway/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
├── appointments-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py
│   ├── models.py
│   ├── repository.py
│   ├── service.py
│   └── database.py
├── notifications-service/
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
├── database/
│   └── init.sql
├── n8n-workflows/
│   ├── telegram-agendar-cita.json
│   ├── telegram-consultar-cita.json
│   ├── telegram-actualizar-cita.json
│   └── telegram-cancelar-cita.json
├── docs/
│   ├── INSTALLATION.md
│   ├── ARCHITECTURE.md
│   └── TEACHING_GUIDE.md
├── docker-compose.yml
└── README.md
```

## 🚀 Instalación Rápida

### Prerrequisitos
- Docker Desktop
- Visual Studio Code (recomendado)
- Git

### Pasos

1. **Clonar el repositorio**
```bash
git clone <repository-url>
cd microservices-class
```

2. **Levantar los servicios**
```bash
docker-compose up -d
```

3. **Verificar que todo está corriendo**
```bash
docker-compose ps
```

4. **Acceder a los servicios**
- API Gateway: http://localhost:8000
- Servicio de Citas: http://localhost:8001
- Servicio de Notificaciones: http://localhost:8002
- pgAdmin: http://localhost:5050
- N8N: http://localhost:5678

## 📚 Documentación Completa

Para guías detalladas, consulta:

- **[Guía de Instalación](docs/INSTALLATION.md)**: Instalación paso a paso en MacOS y Windows
- **[Documentación de Arquitectura](docs/ARCHITECTURE.md)**: Diseño y decisiones arquitectónicas
- **[Guía del Instructor](docs/TEACHING_GUIDE.md)**: Plan de clase y materiales pedagógicos

## 🧪 Pruebas Rápidas

### Crear una cita
```bash
curl -X POST http://localhost:8000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "appointment_date": "2024-12-25T10:00:00",
    "reason": "Consulta general"
  }'
```

### Listar citas
```bash
curl http://localhost:8000/api/appointments
```

### Obtener una cita
```bash
curl http://localhost:8000/api/appointments/1
```

## 🤖 Integración con Telegram

### Configurar Bot de Telegram

1. Hablar con [@BotFather](https://t.me/BotFather) en Telegram
2. Crear un nuevo bot con `/newbot`
3. Guardar el token que te proporciona
4. Configurar webhook en N8N

### Comandos disponibles en Telegram

- **Agendar cita**: Envía mensaje de voz o texto con la solicitud
- **Consultar cita**: "Consultar mi cita del [fecha]"
- **Actualizar cita**: "Cambiar mi cita a [nueva fecha]"
- **Cancelar cita**: "Cancelar mi cita"

## 🔧 Configuración de N8N

1. Acceder a http://localhost:5678
2. Credenciales: `admin` / `admin123`
3. Importar workflows desde `n8n-workflows/`
4. Configurar credenciales de Telegram
5. Activar workflows

## 📖 Objetivos de Aprendizaje

Al completar esta clase, los estudiantes podrán:

1. ✅ Instalar y configurar Docker en su sistema
2. ✅ Comprender y aplicar principios SOLID
3. ✅ Diseñar arquitecturas de microservicios
4. ✅ Implementar patrones de diseño (Repository, Service Layer)
5. ✅ Crear APIs REST con FastAPI
6. ✅ Trabajar con bases de datos PostgreSQL
7. ✅ Orquestar servicios con Docker Compose
8. ✅ Integrar automatizaciones con N8N
9. ✅ Crear bots de Telegram para interfaces conversacionales

## 🐛 Troubleshooting

### Puerto ya en uso
```bash
# Detener servicios
docker-compose down

# Verificar puertos
netstat -ano | findstr :8000
```

### Base de datos no conecta
```bash
# Ver logs
docker-compose logs postgres

# Reiniciar servicio
docker-compose restart postgres
```

### N8N no guarda workflows
```bash
# Verificar volúmenes
docker volume ls

# Recrear volumen si es necesario
docker-compose down -v
docker-compose up -d
```

## 📝 Licencia

Este proyecto es material educativo de código abierto.

## 👨‍🏫 Contacto

Para preguntas sobre la clase o el material, contactar al instructor.

---

**Nota**: Este es un proyecto educativo diseñado para enseñanza de arquitectura de software y buenas prácticas de desarrollo.
