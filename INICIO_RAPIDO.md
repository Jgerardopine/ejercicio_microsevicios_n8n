# 🚀 Inicio Rápido - Sistema de Microservicios

## ¡Bienvenido!

Este proyecto contiene todo el material necesario para impartir una clase completa sobre arquitectura de microservicios con Docker, N8N y Telegram.

## 📦 Contenido del Paquete

```
microservices-class/
├── 📄 README.md                          # Descripción general del proyecto
├── 📄 INICIO_RAPIDO.md                   # Este archivo
├── 📄 docker-compose.yml                 # Orquestación de servicios
├── 📄 .env.example                       # Variables de entorno de ejemplo
│
├── 📁 api-gateway/                       # Microservicio API Gateway
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
│
├── 📁 appointments-service/              # Microservicio de Citas
│   ├── Dockerfile
│   ├── requirements.txt
│   ├── main.py                          # Endpoints
│   ├── models.py                        # Modelos de datos
│   ├── repository.py                    # Patrón Repository
│   ├── service.py                       # Lógica de negocio
│   └── database.py                      # Conexión a BD
│
├── 📁 notifications-service/             # Microservicio de Notificaciones
│   ├── Dockerfile
│   ├── requirements.txt
│   └── main.py
│
├── 📁 database/                          # Base de datos
│   └── init.sql                         # Script de inicialización
│
├── 📁 n8n-workflows/                     # Workflows de N8N
│   ├── README.md                        # Guía de N8N y Telegram
│   └── telegram-agendar-cita-ejemplo.txt
│
└── 📁 docs/                              # Documentación
    ├── GUIA_INSTALACION_COMPLETA.md     # Instalación paso a paso
    └── GUIA_INSTRUCTOR.md               # Plan de clase detallado
```

## 🎯 Uso Rápido

### Para Instructores

1. **Leer primero:**
   - `docs/GUIA_INSTRUCTOR.md` - Plan completo de la clase de 4 horas
   - `docs/GUIA_INSTALACION_COMPLETA.md` - Para preparar tu entorno

2. **Preparación (1 día antes):**
   - Instalar Docker Desktop en tu máquina
   - Probar levantando todos los servicios
   - Crear bot de Telegram de prueba
   - Configurar Ngrok

3. **Durante la clase:**
   - Seguir el plan del `GUIA_INSTRUCTOR.md`
   - Usar diapositivas con los diagramas de arquitectura
   - Hacer demos en vivo del código

### Para Estudiantes

1. **Antes de la clase:**
   - Instalar Docker Desktop (ver `docs/GUIA_INSTALACION_COMPLETA.md`)
   - Instalar Visual Studio Code
   - Crear cuenta de Telegram
   - Crear cuenta en Ngrok (gratuita)

2. **Durante la clase:**
   - Seguir instrucciones del instructor
   - Clonar este repositorio
   - Levantar servicios con `docker compose up -d`

3. **Después de la clase:**
   - Completar ejercicios propuestos
   - Experimentar con el código
   - Crear workflows adicionales en N8N

## 🚀 Inicio en 5 Minutos

### Prerrequisitos
- Docker Desktop instalado y corriendo
- Git instalado

### Pasos

```bash
# 1. Clonar repositorio (o descomprimir el archivo)
cd ~/projects
git clone <tu-repo> microservices-class
cd microservices-class

# 2. Copiar variables de entorno
cp .env.example .env

# 3. Levantar todos los servicios
docker compose up -d

# 4. Esperar a que todos inicien (30-60 segundos)
docker compose ps

# 5. Verificar que funcionan
curl http://localhost:8000/health
```

### Acceder a los Servicios

Una vez levantados, abre en tu navegador:

- **API Gateway**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs (Swagger UI)
- **Servicio de Citas**: http://localhost:8001
- **Servicio de Notificaciones**: http://localhost:8002
- **pgAdmin**: http://localhost:5050 (admin@admin.com / admin123)
- **N8N**: http://localhost:5678 (admin / admin123)

## 📚 Documentación Completa

### 1. Guía de Instalación
**Archivo:** `docs/GUIA_INSTALACION_COMPLETA.md`

Incluye:
- ✅ Instalación en MacOS (paso a paso)
- ✅ Instalación en Windows con WSL2 (paso a paso)
- ✅ Configuración de Visual Studio Code
- ✅ Troubleshooting de problemas comunes
- ✅ Verificación de instalación

### 2. Guía del Instructor
**Archivo:** `docs/GUIA_INSTRUCTOR.md`

Incluye:
- ✅ Plan de clase de 4 horas con tiempos
- ✅ Objetivos de aprendizaje
- ✅ Ejercicios prácticos con soluciones
- ✅ Preguntas de evaluación
- ✅ Tips pedagógicos
- ✅ Troubleshooting durante la clase

### 3. Integración con Telegram
**Archivo:** `n8n-workflows/README.md`

Incluye:
- ✅ Crear bot con BotFather
- ✅ Configurar Ngrok
- ✅ Configurar N8N
- ✅ Workflows de ejemplo
- ✅ Comandos del bot

## 🏗️ Arquitectura del Sistema

### Microservicios

1. **API Gateway** (Puerto 8000)
   - Punto de entrada único
   - Enruta peticiones a servicios
   - Maneja errores globalmente

2. **Servicio de Citas** (Puerto 8001)
   - Gestión de citas médicas
   - Gestión de pacientes
   - Gestión de doctores
   - Implementa principios SOLID

3. **Servicio de Notificaciones** (Puerto 8002)
   - Envío de notificaciones
   - Registro de eventos
   - Historial de mensajes

### Infraestructura

- **PostgreSQL**: Base de datos relacional
- **pgAdmin**: Administración de BD
- **N8N**: Automatización y orquestación
- **Docker**: Contenedorización
- **Docker Compose**: Orquestación

## 🎓 Conceptos Enseñados

### Principios SOLID

✅ **S**ingle Responsibility: Cada clase tiene una única responsabilidad  
✅ **O**pen/Closed: Abierto para extensión, cerrado para modificación  
✅ **L**iskov Substitution: Sustitución sin romper funcionalidad  
✅ **I**nterface Segregation: Interfaces específicas  
✅ **D**ependency Inversion: Depender de abstracciones  

### Patrones de Diseño

✅ **Repository Pattern**: Abstracción de acceso a datos  
✅ **Service Layer Pattern**: Separación lógica de negocio  
✅ **Gateway Pattern**: Punto de entrada único  
✅ **Dependency Injection**: Inyección de dependencias  
✅ **Factory Pattern**: Creación de objetos  

### Tecnologías

✅ Docker & Docker Compose  
✅ FastAPI (Python)  
✅ PostgreSQL  
✅ N8N (Automatización)  
✅ Telegram Bot API  
✅ REST APIs  

## 🧪 Pruebas Rápidas

### Crear una Cita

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

### Listar Citas

```bash
curl http://localhost:8000/api/appointments
```

### Consultar Doctores

```bash
curl http://localhost:8000/api/doctors
```

### Health Check de Todos los Servicios

```bash
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
```

## 🔧 Comandos Útiles

### Docker Compose

```bash
# Levantar servicios
docker compose up -d

# Ver logs en tiempo real
docker compose logs -f

# Ver logs de un servicio específico
docker compose logs -f appointments-service

# Ver estado de servicios
docker compose ps

# Detener servicios
docker compose stop

# Detener y eliminar containers
docker compose down

# Reconstruir un servicio
docker compose up -d --build appointments-service

# Reiniciar un servicio
docker compose restart appointments-service
```

### Docker

```bash
# Ver containers corriendo
docker ps

# Ver todas las imágenes
docker images

# Ver uso de recursos
docker stats

# Entrar a un container
docker exec -it appointments_service bash

# Ver logs de un container
docker logs -f appointments_service
```

## 🐛 Troubleshooting

### Servicios no inician

```bash
# Ver logs detallados
docker compose logs

# Verificar que Docker está corriendo
docker ps

# Detener todo y volver a empezar
docker compose down
docker compose up -d
```

### Puerto ya en uso

```bash
# MacOS/Linux: Encontrar proceso usando el puerto
lsof -i :8000

# Windows: Encontrar proceso
netstat -ano | findstr :8000

# Detener otros proyectos Docker
docker compose down
```

### Base de datos no conecta

```bash
# Ver logs de PostgreSQL
docker compose logs postgres

# Reiniciar solo PostgreSQL
docker compose restart postgres

# Verificar que está escuchando
docker compose exec postgres pg_isready -U admin
```

### N8N no guarda workflows

```bash
# Verificar volumen
docker volume ls | grep n8n

# Si es necesario, recrear volumen
docker compose down -v
docker compose up -d
```

## 📖 Recursos Adicionales

### Documentación Oficial

- [FastAPI](https://fastapi.tiangolo.com/)
- [Docker](https://docs.docker.com/)
- [Docker Compose](https://docs.docker.com/compose/)
- [PostgreSQL](https://www.postgresql.org/docs/)
- [N8N](https://docs.n8n.io/)
- [Telegram Bot API](https://core.telegram.org/bots/api)

### Tutoriales Recomendados

- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)
- [Docker for Beginners](https://docker-curriculum.com/)
- [PostgreSQL Tutorial](https://www.postgresqltutorial.com/)

### Libros

- "Building Microservices" - Sam Newman
- "Clean Architecture" - Robert C. Martin
- "Design Patterns" - Gang of Four
- "Domain-Driven Design" - Eric Evans

## 🎯 Próximos Pasos

### Para Practicar

1. **Nivel Básico:**
   - Agregar endpoint para marcar cita como completada
   - Crear workflow N8N para recordatorios
   - Agregar campo de observaciones a citas

2. **Nivel Intermedio:**
   - Implementar autenticación JWT
   - Agregar servicio de emails
   - Crear dashboard web

3. **Nivel Avanzado:**
   - Implementar circuit breaker pattern
   - Agregar Redis para caché
   - Desplegar en Kubernetes

### Proyecto Completo Sugerido

"Extender el sistema con:
- Microservicio de historiales médicos
- Microservicio de pagos con Stripe
- Sistema de recordatorios automáticos
- Dashboard de analíticas
- App móvil"

## 📞 Soporte

### Problemas Comunes

Revisa primero:
1. `docs/GUIA_INSTALACION_COMPLETA.md` - Sección Troubleshooting
2. Logs de Docker: `docker compose logs`
3. GitHub Issues del repositorio

### Comunidad

- [Stack Overflow](https://stackoverflow.com/) con tags: fastapi, docker, microservices
- [Docker Community Forums](https://forums.docker.com/)
- [FastAPI Discussions](https://github.com/tiangolo/fastapi/discussions)

## 📜 Licencia

Este proyecto es material educativo de código abierto.

## ✨ Créditos

Material creado para enseñanza de arquitectura de software y buenas prácticas de desarrollo.

---

## 🎉 ¡Listo para Empezar!

1. **Instructores**: Lean `docs/GUIA_INSTRUCTOR.md`
2. **Estudiantes**: Lean `docs/GUIA_INSTALACION_COMPLETA.md`
3. **Todos**: Ejecuten `docker compose up -d` y exploren

**¡Disfruten aprendiendo sobre microservicios!** 🚀

---

**Última actualización**: Diciembre 2024  
**Versión**: 1.0  
**Contacto**: [Tu email o información de contacto]
