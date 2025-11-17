# 👨‍🏫 Guía Pedagógica para el Instructor

## Información del Curso

**Nombre**: Arquitectura de Microservicios con Docker y N8N  
**Duración**: 4 horas (240 minutos)  
**Nivel**: Intermedio  
**Pre-requisitos**: Conocimientos básicos de Python, APIs REST, y programación orientada a objetos  

---

## Objetivos de Aprendizaje

Al finalizar esta clase, los estudiantes serán capaces de:

### Conocimientos (Saber)
1. ✅ Explicar los principios SOLID y su aplicación en microservicios
2. ✅ Describir la arquitectura de microservicios y sus ventajas
3. ✅ Identificar patrones de diseño (Repository, Service Layer, Gateway)
4. ✅ Comprender el funcionamiento de Docker y Docker Compose
5. ✅ Conocer herramientas de orquestación como N8N

### Habilidades (Saber Hacer)
1. ✅ Instalar y configurar Docker en diferentes sistemas operativos
2. ✅ Diseñar e implementar microservicios con FastAPI
3. ✅ Aplicar principios SOLID en código Python
4. ✅ Configurar bases de datos PostgreSQL con Docker
5. ✅ Crear integraciones con Telegram usando N8N
6. ✅ Orquestar múltiples servicios con Docker Compose

### Actitudes (Saber Ser)
1. ✅ Valorar la importancia del código limpio y mantenible
2. ✅ Desarrollar pensamiento arquitectónico
3. ✅ Adoptar buenas prácticas de desarrollo
4. ✅ Trabajar con metodologías DevOps

---

## Plan de Clase Detallado

### Bloque 1: Introducción y Conceptos (45 minutos)

#### 1.1 Bienvenida y Presentación (10 min)

**Actividades:**
- Presentación del instructor
- Presentación del proyecto final
- Demostración en vivo del sistema funcionando
- Encuesta rápida sobre experiencia previa

**Materiales:**
- Demo del sistema con Telegram funcionando
- Diagrama de arquitectura en pantalla

**Script sugerido:**
```
"Bienvenidos. Hoy vamos a construir un sistema real de gestión de citas 
médicas usando microservicios. Al final de la clase, tendrán un sistema 
funcionando que pueden controlar desde Telegram.

¿Cuántos han trabajado con Docker? ¿Con microservicios? ¿Conocen los 
principios SOLID?

Perfecto. Vamos a ver todo en contexto práctico."
```

**Demo preparada:**
1. Mostrar Telegram enviando: "Quiero agendar cita con Dr. Pérez mañana a las 10am"
2. Mostrar el bot respondiendo con confirmación
3. Mostrar en pgAdmin la cita creada en base de datos
4. Mostrar logs de Docker de los servicios procesando la petición

#### 1.2 Conceptos Fundamentales (20 min)

**Temas a cubrir:**

**A. ¿Qué son los Microservicios?**
- Definición y características
- Monolito vs Microservicios
- Ventajas y desventajas
- Cuándo usar microservicios

**Puntos clave a enfatizar:**
```
✨ "Cada microservicio es un mini-proyecto independiente"
✨ "Fallar de manera independiente es una característica, no un bug"
✨ "La comunicación entre servicios debe ser explícita y documentada"
```

**Diagrama recomendado en pizarra:**
```
┌─────────────────────────────────────────────┐
│             MONOLITO                         │
│  ┌──────────────────────────────────────┐   │
│  │  UI │ Business Logic │ Data Access   │   │
│  └──────────────────────────────────────┘   │
│              ↓                               │
│      [ Base de Datos ]                       │
└─────────────────────────────────────────────┘

VS

┌─────────────┐    ┌─────────────┐    ┌─────────────┐
│  Servicio   │    │  Servicio   │    │  Servicio   │
│   de API    │───→│     de      │───→│    de       │
│   Gateway   │    │    Citas    │    │Notificaciones│
└─────────────┘    └──────┬──────┘    └─────────────┘
                          ↓
                   [ PostgreSQL ]
```

**B. Principios SOLID**

Explicar cada principio con ejemplo del proyecto:

**S - Single Responsibility**
```python
# ❌ MAL: Una clase hace todo
class AppointmentManager:
    def create(self):
        # Valida datos
        # Conecta a DB
        # Envía email
        # Registra logs
        pass

# ✅ BIEN: Responsabilidades separadas
class AppointmentRepository:  # Solo acceso a datos
    def create(self): pass

class AppointmentService:      # Solo lógica de negocio
    def create(self): pass

class NotificationService:     # Solo notificaciones
    def send(self): pass
```

**O - Open/Closed**
```python
# Abierto para extensión, cerrado para modificación
class BaseRepository:
    def _execute_query(self, query, params):
        # Implementación base
        pass

class AppointmentRepository(BaseRepository):
    # Extiende sin modificar BaseRepository
    def get_by_status(self, status):
        # Nuevo comportamiento
        pass
```

**L - Liskov Substitution**
```python
# Cualquier repositorio debe poder usarse igual
def use_repository(repo: BaseRepository):
    return repo.get_by_id(1)

# Funciona con cualquier repositorio
appointment_repo = AppointmentRepository(conn)
patient_repo = PatientRepository(conn)

use_repository(appointment_repo)  # ✅
use_repository(patient_repo)      # ✅
```

**I - Interface Segregation**
```python
# Interfaces específicas, no genéricas
class IReadable:
    def get_by_id(self): pass
    def get_all(self): pass

class IWriteable:
    def create(self): pass
    def update(self): pass
```

**D - Dependency Inversion**
```python
# ❌ MAL: Dependencia directa
class AppointmentService:
    def __init__(self):
        self.repo = AppointmentRepository(connection)  # Acoplamiento

# ✅ BIEN: Inversión de dependencia
class AppointmentService:
    def __init__(self, repo: AppointmentRepository):  # Inyección
        self.repo = repo
```

#### 1.3 Introducción a Docker (15 min)

**Conceptos:**
- ¿Qué es un container?
- Diferencia con máquinas virtuales
- Imágenes vs Containers
- Docker Compose

**Analogía recomendada:**
```
"Un container es como un paquete de regalo:
- La IMAGEN es la caja vacía (plantilla)
- El CONTAINER es la caja con el regalo dentro (instancia en ejecución)
- Puedes crear muchas cajas (containers) de la misma plantilla (imagen)"
```

**Demostración práctica:**
```bash
# Mostrar containers corriendo
docker ps

# Mostrar imágenes
docker images

# Ver recursos usados
docker stats

# Entrar a un container
docker exec -it appointments_service bash
```

**Preguntas para la clase:**
- ¿Qué pasa si un container falla?
- ¿Dónde se guardan los datos?
- ¿Cómo se comunican los containers?

---

### Bloque 2: Hands-on Setup (60 minutos)

#### 2.1 Verificación de Instalaciones (15 min)

**Checklist con los estudiantes:**

```bash
# Todos ejecutan en sus máquinas:
docker --version
docker compose version
git --version
code --version  # VS Code

# Test rápido
docker run --rm hello-world
```

**Puntos de atención:**
- Estudiantes en Windows: verificar WSL2 está corriendo
- Estudiantes en Mac M1/M2: verificar que tienen versión correcta
- Docker Desktop debe estar corriendo (icono verde)

**Troubleshooting común:**
- "Docker daemon is not running": Abrir Docker Desktop
- "Permission denied": En Linux, agregar usuario a grupo docker
- Puerto en uso: `docker compose down` en otros proyectos

#### 2.2 Clonar y Explorar Proyecto (20 min)

**Actividad guiada:**

```bash
# Paso 1: Clonar
cd ~/projects
git clone <repo-url> microservices-class
cd microservices-class

# Paso 2: Explorar estructura
tree -L 2  # o ls -R

# Paso 3: Abrir en VS Code
code .
```

**Tour del código (10 min):**

Abrir archivos en orden y explicar:

1. **`docker-compose.yml`**
   - "Este es el director de orquesta"
   - Mostrar definición de cada servicio
   - Explicar networks, volumes, depends_on

2. **`database/init.sql`**
   - Modelo de datos
   - Relaciones entre tablas
   - Índices para performance

3. **`appointments-service/main.py`**
   - Endpoints principales
   - Dependency Injection con `Depends`
   - Decoradores de FastAPI

4. **`appointments-service/models.py`**
   - Validación con Pydantic
   - Type hints
   - Documentación automática

5. **`appointments-service/repository.py`**
   - Patrón Repository
   - Separación de concerns
   - Queries SQL

6. **`appointments-service/service.py`**
   - Lógica de negocio
   - Validaciones
   - Orquestación de repositorios

**Preguntas de comprensión:**
- ¿Por qué separar models, repository y service?
- ¿Qué pasa si queremos cambiar de PostgreSQL a MongoDB?
- ¿Dónde agregaríamos una nueva validación de negocio?

#### 2.3 Levantar Servicios (25 min)

**Actividad práctica:**

```bash
# Paso 1: Construir imágenes
docker compose build

# Mostrar progreso, explicar capas de Docker
# Explicar cache de imágenes
```

**⏰ PAUSA TÉCNICA (5 min)** mientras construyen las imágenes

```bash
# Paso 2: Levantar servicios
docker compose up -d

# Mostrar logs en tiempo real
docker compose logs -f

# Explicar cada servicio inicializando
```

**Verificación colectiva:**

Pedir a todos que abran en su navegador:

1. ✅ http://localhost:8000 - API Gateway
2. ✅ http://localhost:8000/docs - Swagger UI
3. ✅ http://localhost:5050 - pgAdmin
4. ✅ http://localhost:5678 - N8N

**Configurar pgAdmin juntos:**
- Host: `postgres` (no localhost!)
- Port: 5432
- Database: appointments
- User: admin / admin123

**Actividad:** Explorar las tablas en pgAdmin
- Ver datos de ejemplo
- Ejecutar query: `SELECT * FROM appointments_full;`

---

### Bloque 3: Profundizando en la Arquitectura (45 minutos)

#### 3.1 Análisis del Flujo de Peticiones (20 min)

**Ejercicio de trazabilidad:**

Realizar una petición y seguir el flujo:

```bash
# Ejecutar petición
curl -X POST http://localhost:8000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": 1,
    "doctor_id": 1,
    "appointment_date": "2024-12-25T14:00:00",
    "reason": "Seguimiento"
  }'
```

**Seguir el rastro juntos:**

1. **API Gateway recibe** (`api-gateway/main.py:create_appointment`)
   ```python
   # Punto de entrada
   @app.post("/api/appointments")
   async def create_appointment(request: Request):
   ```

2. **Gateway delega** a servicio de citas
   ```python
   response = await http_client.post(
       f"{APPOINTMENTS_SERVICE}/appointments",
       json=body
   )
   ```

3. **Servicio de citas** procesa (`appointments-service/main.py`)
   ```python
   @app.post("/appointments", response_model=AppointmentResponse)
   def create_appointment(
       appointment: AppointmentCreate,
       service: AppointmentService = Depends(get_appointment_service)
   ):
       return service.create_appointment(appointment)
   ```

4. **Service layer** valida y orquesta (`service.py`)
   ```python
   def create_appointment(self, appointment):
       # Validar paciente existe
       patient = self.patient_repo.get_by_id(appointment.patient_id)
       # Validar fecha futura
       # Crear cita
       new_appointment = self.appointment_repo.create(appointment)
       # Enviar notificación
       self._send_notification_async(...)
   ```

5. **Repository** ejecuta query (`repository.py`)
   ```python
   def create(self, appointment):
       query = "INSERT INTO appointments ..."
       # Ejecutar y retornar
   ```

6. **Notificación** enviada a otro servicio

**Dibujar diagrama de secuencia en pizarra:**

```
Cliente → API Gateway → Appointments Service → Service Layer → Repository → DB
                                    ↓
                          Notifications Service
```

**Discusión:**
- ¿Por qué no comunicarse directamente con el servicio de citas?
- ¿Qué ventaja tiene el API Gateway?
- ¿Qué pasa si el servicio de notificaciones falla?

#### 3.2 Aplicación de SOLID - Código en Vivo (25 min)

**Ejercicio práctico: Agregar nueva funcionalidad**

**Objetivo:** Agregar endpoint para buscar citas por fecha

**Paso 1: Discutir diseño (5 min)**
- ¿Dónde va el nuevo código?
- ¿Qué capas necesitamos tocar?
- ¿Qué principios SOLID aplicamos?

**Paso 2: Implementación en vivo (15 min)**

**En `repository.py`:**
```python
def get_by_date_range(self, start_date: datetime, end_date: datetime):
    """
    SRP: Repository solo accede a datos
    OCP: Extendemos sin modificar métodos existentes
    """
    query = """
        SELECT id, patient_id, doctor_id, appointment_date, status, 
               reason, notes, created_at, updated_at
        FROM appointments
        WHERE appointment_date BETWEEN %s AND %s
        ORDER BY appointment_date
    """
    results = self._execute_query(query, (start_date, end_date))
    return [AppointmentResponse(**row) for row in results]
```

**En `service.py`:**
```python
def get_appointments_by_date_range(
    self, 
    start_date: datetime, 
    end_date: datetime
) -> List[AppointmentResponse]:
    """
    SRP: Service maneja lógica de negocio
    """
    # Validación de negocio
    if start_date >= end_date:
        raise ValueError("Fecha inicial debe ser menor que fecha final")
    
    # Delegar a repository
    return self.appointment_repo.get_by_date_range(start_date, end_date)
```

**En `main.py`:**
```python
@app.get("/appointments/by-date")
def get_appointments_by_date(
    start_date: datetime,
    end_date: datetime,
    service: AppointmentService = Depends(get_appointment_service)
):
    """
    DIP: Dependemos de abstracción (service), no implementación
    """
    try:
        return service.get_appointments_by_date_range(start_date, end_date)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
```

**Paso 3: Probar (5 min)**

```bash
# Reconstruir servicio
docker compose up -d --build appointments-service

# Probar endpoint
curl "http://localhost:8001/appointments/by-date?start_date=2024-12-01T00:00:00&end_date=2024-12-31T23:59:59"
```

**Reflexión:**
- ¿Tuvimos que modificar código existente? (OCP)
- ¿Cada clase tiene una única responsabilidad? (SRP)
- ¿Podríamos cambiar la implementación del repository? (DIP)

---

### Bloque 4: Integración con N8N y Telegram (60 minutos)

#### 4.1 Introducción a N8N (10 min)

**¿Qué es N8N?**
- Herramienta de automatización (como Zapier pero open source)
- Workflows visuales
- Integraciones con cientos de servicios
- Ideal para orquestación sin código

**Casos de uso:**
- Integrar Telegram con nuestros servicios
- Automatizar recordatorios
- Procesar mensajes de voz
- Orquestar flujos complejos

**Demo rápida:**
1. Abrir N8N: http://localhost:5678
2. Login: admin / admin123
3. Mostrar interfaz
4. Crear workflow simple de prueba

#### 4.2 Configurar Bot de Telegram (15 min)

**Actividad guiada paso a paso:**

**Paso 1: Crear bot**
1. Todos abren Telegram
2. Buscar: @BotFather
3. Enviar: `/newbot`
4. Seguir instrucciones:
   - Nombre: "Citas Médicas Bot [TuNombre]"
   - Username: "citas_medicas_[tunombre]_bot"
5. **Guardar el token** (no compartir en pantalla!)

**Paso 2: Configurar Ngrok**

```bash
# Instalar ngrok (si no lo tienen)
# MacOS
brew install ngrok

# Ubuntu/WSL
curl -s https://ngrok-agent.s3.amazonaws.com/ngrok.asc | \
  sudo tee /etc/apt/trusted.gpg.d/ngrok.asc >/dev/null && \
  echo "deb https://ngrok-agent.s3.amazonaws.com buster main" | \
  sudo tee /etc/apt/sources.list.d/ngrok.list && \
  sudo apt update && sudo apt install ngrok

# Autenticar (crear cuenta en ngrok.com)
ngrok config add-authtoken TU_TOKEN

# Crear túnel
ngrok http 5678
```

**Anotar URL pública** (ej: https://abc123.ngrok.io)

**Paso 3: Configurar credenciales en N8N**
1. N8N → Credentials → Add Credential
2. Buscar: Telegram
3. Access Token: [tu token de BotFather]
4. Save

#### 4.3 Crear Primer Workflow (20 min)

**Workflow: Echo Bot Simple**

**Objetivo:** Bot que responde lo que le envías (para probar conexión)

**Paso 1: Crear workflow**
1. N8N → New Workflow
2. Nombre: "Telegram Echo Bot"

**Paso 2: Agregar nodos**

**Nodo 1: Telegram Trigger**
- Buscar "Telegram Trigger"
- Credential: [la que creamos]
- Updates: "Message"

**Nodo 2: Function**
- Conectar desde Telegram Trigger
- Código:
```javascript
const message = $input.first().json.message.text;
const chatId = $input.first().json.message.chat.id;

return {
  json: {
    chatId: chatId,
    text: `Recibí tu mensaje: "${message}"`
  }
};
```

**Nodo 3: Telegram**
- Conectar desde Function
- Operation: "Send Message"
- Chat ID: `={{$json.chatId}}`
- Text: `={{$json.text}}`

**Paso 3: Activar workflow**
- Toggle "Active" en esquina superior
- Save

**Paso 4: Probar**
1. Buscar tu bot en Telegram
2. Enviar: `/start`
3. Enviar: "Hola"
4. Verificar respuesta

**Troubleshooting:**
- Si no responde: verificar webhook en ngrok
- Ver logs en N8N: click en nodo → Executions

#### 4.4 Workflow Completo: Agendar Cita (15 min)

**Demostración del instructor** (no hands-on, solo observar)

**Workflow complejo:**
1. Telegram Trigger
2. AI Node - Extraer información del mensaje
3. HTTP Request - Obtener doctores
4. Function - Validar y formatear datos
5. HTTP Request - Crear cita
6. Telegram - Enviar confirmación

**Mostrar en funcionamiento:**
```
Mensaje a bot: "Quiero agendar cita con Dr. Pérez para mañana a las 10am por dolor de cabeza"

Bot responde:
"✅ Cita agendada!
- Doctor: Dr. Juan Pérez
- Fecha: 2024-12-16 10:00
- ID: #123"
```

**Explicar cada nodo** y su propósito

**Compartir archivo del workflow:**
- N8N → Download Workflow
- Proporcionar archivo a estudiantes

---

### Bloque 5: Ejercicios Prácticos (30 minutos)

#### Ejercicio 1: Modificar Endpoint (10 min)

**Objetivo:** Agregar filtro por especialidad de doctor

**Tareas:**
1. En `repository.py`, crear método `get_by_specialty`
2. En `main.py`, agregar endpoint `/doctors/specialty/{specialty}`
3. Probar con curl

**Solución:**
```python
# repository.py
def get_by_specialty(self, specialty: str) -> List[DoctorResponse]:
    query = """
        SELECT id, name, specialty, email, phone, created_at, updated_at
        FROM doctors
        WHERE specialty ILIKE %s
        ORDER BY name
    """
    results = self._execute_query(query, (f"%{specialty}%",))
    return [DoctorResponse(**row) for row in results]

# main.py
@app.get("/doctors/specialty/{specialty}")
def get_doctors_by_specialty(specialty: str):
    conn = get_db_connection()
    doctor_repo = DoctorRepository(conn)
    doctors = doctor_repo.get_by_specialty(specialty)
    conn.close()
    return doctors
```

#### Ejercicio 2: Workflow de Consulta (10 min)

**Objetivo:** Crear workflow que muestre citas de un paciente

**Tareas:**
1. Importar template base
2. Configurar HTTP Request a `/api/appointments?patient_id=1`
3. Formatear respuesta con Function
4. Enviar por Telegram

#### Ejercicio 3: Validación Avanzada (10 min)

**Objetivo:** No permitir citas los domingos

**Tareas:**
1. En `service.py`, agregar validación en `create_appointment`
2. Lanzar `ValueError` si es domingo
3. Probar creando cita un domingo

**Solución:**
```python
def create_appointment(self, appointment: AppointmentCreate):
    # ... código existente ...
    
    # Nueva validación: No domingos
    if appointment.appointment_date.weekday() == 6:  # 6 = domingo
        raise ValueError("No se pueden agendar citas los domingos")
    
    # ... resto del código ...
```

---

### Bloque 6: Cierre y Recursos (20 minutos)

#### 6.1 Recapitulación (10 min)

**Repaso interactivo:**

**Pregunta 1:** "¿Qué principio SOLID aplicamos al separar Repository y Service?"
- Respuesta esperada: SRP (Single Responsibility)

**Pregunta 2:** "¿Por qué usamos API Gateway en lugar de llamar directo a cada servicio?"
- Respuesta esperada: Punto único de entrada, facilita autenticación, balanceo, etc.

**Pregunta 3:** "¿Qué ventaja tiene Docker Compose sobre Docker solo?"
- Respuesta esperada: Orquestar múltiples servicios, definir redes y volúmenes

**Logros de hoy:**
- ✅ Configuraron entorno Docker
- ✅ Comprendieron arquitectura de microservicios
- ✅ Aplicaron principios SOLID
- ✅ Crearon integraciones con Telegram
- ✅ Trabajaron con N8N

#### 6.2 Recursos Adicionales (5 min)

**Material de referencia:**
1. Documentación del proyecto: `README.md`
2. Guía de instalación: `docs/GUIA_INSTALACION_COMPLETA.md`
3. Arquitectura: `docs/ARCHITECTURE.md`

**Recursos externos:**
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Docker Documentation](https://docs.docker.com/)
- [N8N Documentation](https://docs.n8n.io/)
- [Telegram Bot API](https://core.telegram.org/bots)

**Libros recomendados:**
- "Building Microservices" - Sam Newman
- "Clean Architecture" - Robert C. Martin
- "Design Patterns" - Gang of Four

#### 6.3 Próximos Pasos (5 min)

**Desafíos para practicar:**

**Nivel Básico:**
1. Agregar endpoint para marcar cita como completada
2. Crear workflow N8N para enviar recordatorios
3. Agregar campo de observaciones a las citas

**Nivel Intermedio:**
4. Implementar autenticación JWT en API Gateway
5. Agregar servicio de emails (nuevo microservicio)
6. Crear dashboard web con las estadísticas

**Nivel Avanzado:**
7. Implementar circuit breaker pattern
8. Agregar Redis para caché
9. Desplegar en Kubernetes
10. Implementar event sourcing

**Proyecto final sugerido:**
"Extender el sistema con un microservicio de pagos que se integre con Stripe y permita pagos desde Telegram"

---

## Evaluación de Aprendizaje

### Evaluación Formativa (Durante la Clase)

**Preguntas de verificación:**
- Después de explicar SOLID: "¿Qué principio estamos aplicando aquí?"
- Durante coding: "¿Por qué ponemos esto en el Service y no en el Repository?"
- Al ver workflows: "¿Qué pasa si este nodo falla?"

**Observar:**
- ¿Los estudiantes siguen los pasos?
- ¿Hacen preguntas relevantes?
- ¿Experimentan con el código?

### Evaluación Sumativa (Post-Clase)

**Rubrica de evaluación:**

| Criterio | Excelente (4) | Bueno (3) | Suficiente (2) | Insuficiente (1) |
|----------|---------------|-----------|----------------|------------------|
| **SOLID** | Aplica todos correctamente | Aplica 3-4 principios | Aplica 1-2 principios | No aplica |
| **Docker** | Maneja Docker Compose con soltura | Levanta servicios correctamente | Necesita ayuda | No logra levantar servicios |
| **APIs** | Crea endpoints complejos | Crea endpoints simples | Modifica existentes | No puede trabajar con APIs |
| **N8N** | Crea workflows complejos | Crea workflows simples | Importa workflows | No logra usar N8N |

**Proyecto evaluable:**
"Crear un nuevo microservicio de historial médico que:
- Siga principios SOLID
- Se integre con los servicios existentes
- Tenga al menos 3 endpoints
- Incluya un workflow de N8N para consultarlo desde Telegram"

---

## Troubleshooting de Clase

### Problemas Técnicos Comunes

**Problema 1: Docker no inicia**
- Solución rápida: Reiniciar Docker Desktop
- Plan B: Trabajar en pares con alguien que funcione

**Problema 2: Puerto en uso**
```bash
# Encontrar proceso
lsof -i :8000  # MacOS/Linux
netstat -ano | findstr :8000  # Windows

# Detener otros proyectos
docker compose down
```

**Problema 3: Ngrok no conecta**
- Verificar cuenta está autenticada
- Usar URL alternativa de compañero
- Continuar sin bot temporalmente

**Problema 4: Diferentes velocidades**
- Tener ejercicios extra para los rápidos
- Permitir trabajo en pares
- Grabación de pantalla para los que van atrás

### Gestión del Tiempo

**Si vas retrasado:**
- Priorizar: Bloques 1, 2, 4
- Reducir: Bloque 3 (hacer solo demo, no hands-on)
- Omitir: Ejercicio 3 del Bloque 5

**Si vas adelantado:**
- Profundizar en patrones de diseño
- Mostrar despliegue en producción
- Discutir escalabilidad y performance

---

## Preparación del Instructor

### Antes de la Clase (1 semana)

- [ ] Probar todo el código en sistema limpio
- [ ] Verificar todas las URLs y comandos
- [ ] Preparar cuenta de Telegram de prueba
- [ ] Configurar Ngrok con cuenta permanente
- [ ] Tener workflows de N8N listos para importar

### Día Anterior

- [ ] Revisar presentación
- [ ] Probar demo completa
- [ ] Verificar internet en aula
- [ ] Preparar código de emergencia en USB
- [ ] Revisar ejercicios

### 1 Hora Antes

- [ ] Llegar temprano al aula
- [ ] Probar proyector y audio
- [ ] Abrir todas las URLs necesarias
- [ ] Levantar servicios en tu máquina
- [ ] Tener terminal y navegador listos

### Durante la Clase

- [ ] Pedir preguntas regularmente
- [ ] Circular por el aula
- [ ] Hacer pausas cada 45 min
- [ ] Tomar fotos/notas de problemas
- [ ] Estar atento a señales de confusión

### Después de la Clase

- [ ] Recoger feedback
- [ ] Compartir código en repositorio
- [ ] Enviar recursos adicionales
- [ ] Responder preguntas post-clase
- [ ] Actualizar materiales según feedback

---

## FAQ del Instructor

**P: ¿Qué hago si la mitad de la clase no tiene Docker instalado?**
R: Tener máquina virtual con todo configurado accesible vía VNC o compartir tu pantalla para que sigan visualmente.

**P: ¿Cómo manejo diferentes niveles de experiencia?**
R: Trabajo en pares: juntar principiantes con avanzados. Tener ejercicios extra para rápidos.

**P: ¿Es mucho contenido para 4 horas?**
R: Sí, es intensivo. Priorizar comprensión sobre completar todo. Mejor entender bien lo básico.

**P: ¿Necesito saber N8N antes de enseñar?**
R: Básico sí. Practicar workflows 2-3 días antes. Es muy intuitivo.

**P: ¿Qué hago si alguien tiene Mac M1 con problemas?**
R: Docker Desktop para Apple Silicon funciona bien. Verificar que tienen versión correcta.

---

## Material de Apoyo para Estudiantes

### Cheat Sheet de Comandos

**Docker:**
```bash
docker ps                          # Ver containers
docker compose up -d               # Levantar servicios
docker compose down                # Detener servicios
docker compose logs -f [servicio]  # Ver logs
docker compose restart [servicio]  # Reiniciar servicio
```

**Testing:**
```bash
# Health checks
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health

# Crear cita
curl -X POST http://localhost:8000/api/appointments \
  -H "Content-Type: application/json" \
  -d '{"patient_id":1,"doctor_id":1,"appointment_date":"2024-12-25T10:00:00","reason":"Test"}'
```

**N8N:**
- Activar workflow: Toggle en esquina superior derecha
- Ver ejecuciones: Click en nodo → View executions
- Debug: Ejecutar workflow manualmente con "Execute Workflow"

---

## Contacto y Soporte Post-Clase

**Canal de Slack/Discord:** [Crear canal específico para la clase]

**Horario de consultas:** [Definir horario]

**Email:** [tu-email@example.com]

**Repositorio:** [URL del repositorio Git]

---

**Última actualización**: Diciembre 2024
**Versión de la guía**: 1.0
**Instructor**: [Tu Nombre]
