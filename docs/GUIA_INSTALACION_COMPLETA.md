# 📚 Guía Completa de Instalación

## Índice
1. [Prerrequisitos](#prerrequisitos)
2. [Instalación en MacOS](#instalación-en-macos)
3. [Instalación en Windows con WSL2](#instalación-en-windows-con-wsl2)
4. [Configuración de Visual Studio Code](#configuración-de-visual-studio-code)
5. [Verificación de Instalación](#verificación-de-instalación)
6. [Instalación del Proyecto](#instalación-del-proyecto)

---

## Prerrequisitos

### Hardware Mínimo
- **CPU**: 2 cores (4 cores recomendado)
- **RAM**: 8 GB mínimo (16 GB recomendado)
- **Disco**: 20 GB libres
- **Internet**: Conexión estable

### Software Necesario
- [ ] Docker Desktop
- [ ] Visual Studio Code
- [ ] Git
- [ ] Navegador web moderno
- [ ] Cuenta de Telegram

### Cuentas Requeridas
- [ ] Cuenta de Docker Hub (gratuita)
- [ ] Cuenta de Ngrok (gratuita) - Para desarrollo local
- [ ] Cuenta de Telegram

---

## Instalación en MacOS

### Paso 1: Instalar Homebrew (si no lo tienes)

Homebrew es el gestor de paquetes más popular para MacOS.

```bash
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
```

**Verificar instalación:**
```bash
brew --version
```

### Paso 2: Instalar Git

```bash
brew install git
```

**Verificar:**
```bash
git --version
```

### Paso 3: Instalar Docker Desktop

**Opción A: Descarga Manual**

1. Visitar: https://www.docker.com/products/docker-desktop
2. Descargar **Docker Desktop for Mac**
3. Elegir versión según tu chip:
   - **Apple Silicon (M1/M2/M3)**: Mac with Apple silicon
   - **Intel**: Mac with Intel chip
4. Abrir el archivo `.dmg` descargado
5. Arrastrar Docker a la carpeta Aplicaciones
6. Abrir Docker Desktop desde Aplicaciones
7. Aceptar términos y condiciones
8. Seguir el asistente de configuración

**Opción B: Con Homebrew**

```bash
brew install --cask docker
```

### Paso 4: Configurar Docker Desktop

1. **Abrir Docker Desktop**
2. **Ir a Settings** (⚙️ icono de configuración)
3. **Configurar Recursos**:
   ```
   Resources → Advanced:
   - CPUs: 4 (o al menos 2)
   - Memory: 8 GB (o al menos 4 GB)
   - Swap: 2 GB
   - Disk image size: 60 GB
   ```
4. **Habilitar Kubernetes** (Opcional para esta clase):
   ```
   Kubernetes → Enable Kubernetes: ✅
   ```
5. Click en **Apply & Restart**

### Paso 5: Verificar Instalación

```bash
# Verificar versión de Docker
docker --version

# Verificar Docker Compose
docker compose version

# Verificar que Docker está corriendo
docker run hello-world
```

**Salida esperada:**
```
Hello from Docker!
This message shows that your installation appears to be working correctly.
```

### Paso 6: Instalar Visual Studio Code

**Opción A: Descarga Manual**
1. Visitar: https://code.visualstudio.com/
2. Descargar para MacOS
3. Instalar y abrir

**Opción B: Con Homebrew**
```bash
brew install --cask visual-studio-code
```

### Paso 7: Extensiones de VS Code

Instalar las siguientes extensiones:

```bash
# Abrir VS Code desde terminal
code .

# O instalar extensiones desde CLI
code --install-extension ms-azuretools.vscode-docker
code --install-extension ms-python.python
code --install-extension ms-vscode-remote.remote-containers
```

**Extensiones recomendadas:**
- Docker (ms-azuretools.vscode-docker)
- Python (ms-python.python)
- Remote - Containers (ms-vscode-remote.remote-containers)
- REST Client (humao.rest-client)

---

## Instalación en Windows con WSL2

### Paso 1: Habilitar WSL2

**Método 1: Comando Rápido (Windows 10 versión 2004+ o Windows 11)**

Abrir **PowerShell como Administrador** y ejecutar:

```powershell
wsl --install
```

Este comando:
- Habilita WSL
- Instala WSL2
- Instala Ubuntu por defecto
- Configura WSL2 como versión predeterminada

**Reiniciar** el sistema después de la instalación.

**Método 2: Manual (si el método 1 no funciona)**

1. **Habilitar característica WSL**:
```powershell
dism.exe /online /enable-feature /featurename:Microsoft-Windows-Subsystem-Linux /all /norestart
```

2. **Habilitar característica de Máquina Virtual**:
```powershell
dism.exe /online /enable-feature /featurename:VirtualMachinePlatform /all /norestart
```

3. **Reiniciar** el sistema

4. **Descargar e instalar** el paquete de actualización de kernel de Linux:
   - Descargar: https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi
   - Ejecutar el instalador

5. **Establecer WSL2 como versión predeterminada**:
```powershell
wsl --set-default-version 2
```

### Paso 2: Instalar Distribución Linux

**Opción A: Ubuntu desde Microsoft Store**

1. Abrir **Microsoft Store**
2. Buscar **Ubuntu**
3. Instalar **Ubuntu 22.04 LTS** (recomendado)
4. Click en **Abrir** o buscar "Ubuntu" en el menú inicio
5. Primera vez te pedirá crear usuario y contraseña

**Opción B: Desde PowerShell**

```powershell
wsl --install -d Ubuntu-22.04
```

### Paso 3: Configurar Ubuntu en WSL2

Abrir Ubuntu desde el menú de inicio:

```bash
# Actualizar repositorios
sudo apt update && sudo apt upgrade -y

# Instalar herramientas esenciales
sudo apt install -y \
    build-essential \
    curl \
    wget \
    git \
    unzip \
    ca-certificates \
    gnupg \
    lsb-release
```

### Paso 4: Instalar Docker Desktop en Windows

1. **Descargar Docker Desktop**:
   - Ir a: https://www.docker.com/products/docker-desktop
   - Descargar **Docker Desktop for Windows**

2. **Ejecutar instalador** (`Docker Desktop Installer.exe`)

3. **Configuración durante instalación**:
   - ✅ **Use WSL 2 instead of Hyper-V** (recomendado)
   - ✅ **Add shortcut to desktop**

4. **Reiniciar** cuando se solicite

5. **Primera vez abriendo Docker Desktop**:
   - Aceptar términos de servicio
   - Opcionalmente crear cuenta o skip
   - Completar tutorial o skip

### Paso 5: Integrar Docker con WSL2

1. **Abrir Docker Desktop**
2. **Ir a Settings** (⚙️ icono superior derecho)
3. **General**:
   - ✅ Use the WSL 2 based engine
4. **Resources → WSL Integration**:
   - ✅ Enable integration with my default WSL distro
   - ✅ Ubuntu-22.04 (o tu distribución instalada)
5. **Resources → Advanced**:
   ```
   CPUs: 4
   Memory: 8 GB
   Swap: 2 GB
   Disk image size: 60 GB
   ```
6. Click **Apply & Restart**

### Paso 6: Verificar Instalación en WSL

Abrir Ubuntu en WSL y ejecutar:

```bash
# Verificar Docker
docker --version

# Verificar Docker Compose
docker compose version

# Probar Docker
docker run hello-world

# Verificar versión de WSL
wsl --list --verbose
```

**Salida esperada de `wsl --list --verbose`:**
```
  NAME            STATE           VERSION
* Ubuntu-22.04    Running         2
```

El asterisco (*) indica la distribución predeterminada y VERSION debe ser 2.

### Paso 7: Instalar Visual Studio Code en Windows

1. **Descargar VS Code**:
   - Ir a: https://code.visualstudio.com/
   - Descargar instalador para Windows
   - Ejecutar instalador

2. **Durante instalación, marcar**:
   - ✅ Add "Open with Code" action to Windows Explorer context menu
   - ✅ Add to PATH

### Paso 8: Configurar VS Code con WSL

1. **Abrir VS Code en Windows**

2. **Instalar extensión WSL**:
   - Ir a Extensions (Ctrl+Shift+X)
   - Buscar: **WSL**
   - Instalar: **Remote - WSL** (de Microsoft)

3. **Instalar extensiones adicionales**:
   - Docker (ms-azuretools.vscode-docker)
   - Python (ms-python.python)
   - REST Client (humao.rest-client)

4. **Conectar VS Code a WSL**:
   - Presionar `F1` o `Ctrl+Shift+P`
   - Escribir: `WSL: Connect to WSL`
   - Seleccionar distribución (Ubuntu-22.04)

**Alternativamente, desde Ubuntu WSL:**
```bash
# Navegar a tu directorio de proyecto
cd ~

# Abrir VS Code conectado a WSL
code .
```

### Paso 9: Configurar Git en WSL

```bash
# Configurar usuario
git config --global user.name "Tu Nombre"
git config --global user.email "tu@email.com"

# Verificar configuración
git config --list
```

### Paso 10: Mejoras de Rendimiento WSL2

**Crear archivo de configuración WSL:**

En Windows, crear archivo: `C:\Users\TuUsuario\.wslconfig`

```ini
[wsl2]
memory=8GB
processors=4
swap=2GB
localhostForwarding=true
```

**Reiniciar WSL:**
```powershell
# En PowerShell (Windows)
wsl --shutdown

# Esperar unos segundos y volver a abrir Ubuntu
```

---

## Configuración de Visual Studio Code

### Configuración Recomendada

**Archivo: `.vscode/settings.json`** (en tu proyecto)

```json
{
  "editor.formatOnSave": true,
  "editor.codeActionsOnSave": {
    "source.organizeImports": true
  },
  "python.linting.enabled": true,
  "python.linting.pylintEnabled": false,
  "python.linting.flake8Enabled": true,
  "python.formatting.provider": "black",
  "[python]": {
    "editor.defaultFormatter": "ms-python.python",
    "editor.tabSize": 4
  },
  "files.exclude": {
    "**/__pycache__": true,
    "**/.pytest_cache": true,
    "**/*.pyc": true
  },
  "docker.showStartPage": false
}
```

### Extensiones Esenciales por Categoría

**Docker & Containers:**
- Docker (ms-azuretools.vscode-docker)
- Remote - Containers (ms-vscode-remote.remote-containers)

**Python Development:**
- Python (ms-python.python)
- Pylance (ms-python.vscode-pylance)

**API Development:**
- REST Client (humao.rest-client)
- Thunder Client (rangav.vscode-thunder-client)

**Database:**
- PostgreSQL (ms-ossdata.vscode-postgresql)

**Git:**
- GitLens (eamodio.gitlens)

**Utilidades:**
- YAML (redhat.vscode-yaml)
- Markdown All in One (yzhang.markdown-all-in-one)

---

## Verificación de Instalación

### Checklist de Verificación

**MacOS / Windows con WSL:**

```bash
# 1. Verificar Docker
docker --version
# Esperado: Docker version 24.x.x o superior

# 2. Verificar Docker Compose
docker compose version
# Esperado: Docker Compose version v2.x.x o superior

# 3. Verificar Git
git --version
# Esperado: git version 2.x.x o superior

# 4. Verificar que Docker está corriendo
docker ps
# Esperado: Lista de containers (puede estar vacía)

# 5. Probar creación de container
docker run --rm hello-world
# Esperado: Mensaje de "Hello from Docker!"

# 6. Verificar Docker Compose funciona
echo "version: '3.8'
services:
  test:
    image: alpine
    command: echo 'Test exitoso'" > test-compose.yml

docker compose -f test-compose.yml up
rm test-compose.yml
# Esperado: Ver "Test exitoso" en la salida
```

**Solo Windows con WSL:**

```powershell
# En PowerShell (Windows)
wsl --list --verbose
# Esperado: Ubuntu-22.04 con VERSION 2 y STATE Running
```

### Troubleshooting Común

#### MacOS

**Problema: "Docker daemon is not running"**
```bash
# Solución: Abrir Docker Desktop manualmente
open -a Docker
# Esperar a que el icono de Docker en la barra superior muestre "running"
```

**Problema: Permiso denegado al ejecutar Docker**
```bash
# Verificar que tu usuario está en el grupo docker (no debería ser necesario en Mac)
# Si persiste, reiniciar Docker Desktop
```

#### Windows WSL

**Problema: "WSL 2 requires an update to its kernel component"**
```powershell
# Descargar e instalar:
# https://wslstorestorage.blob.core.windows.net/wslblob/wsl_update_x64.msi
```

**Problema: "The WSL 2 Linux kernel is now installed using a separate MSI update package"**
```powershell
wsl --update
```

**Problema: Docker no se conecta desde WSL**
```bash
# Verificar integración en Docker Desktop
# Settings → Resources → WSL Integration
# Habilitar tu distribución

# Reiniciar Docker Desktop
```

**Problema: "Cannot connect to the Docker daemon"**
```bash
# En WSL, verificar que Docker Desktop está corriendo
ps aux | grep docker

# Si no aparece, iniciar Docker Desktop desde Windows
```

**Problema: Lentitud en WSL2**
```powershell
# Aumentar memoria en .wslconfig
# Reiniciar WSL
wsl --shutdown
```

---

## Instalación del Proyecto

### Paso 1: Clonar el Repositorio

```bash
# Navegar a tu carpeta de proyectos
cd ~/projects  # o cd ~/ en Windows WSL

# Clonar repositorio
git clone <repository-url> microservices-class
cd microservices-class
```

**Si no tienes repositorio Git:**
```bash
# Crear carpeta del proyecto
mkdir -p ~/projects/microservices-class
cd ~/projects/microservices-class

# Crear estructura de carpetas
mkdir -p api-gateway appointments-service notifications-service database n8n-workflows docs
```

### Paso 2: Configurar Variables de Entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar con tu editor preferido
nano .env  # o code .env
```

**Contenido mínimo del `.env`:**
```env
DATABASE_URL=postgresql://admin:admin123@postgres:5432/appointments
APPOINTMENTS_SERVICE_URL=http://appointments-service:8001
NOTIFICATIONS_SERVICE_URL=http://notifications-service:8002
```

### Paso 3: Abrir Proyecto en VS Code

```bash
# Desde la carpeta del proyecto
code .
```

**En Windows con WSL:**
```bash
# Asegúrate de estar en WSL (Ubuntu)
cd ~/projects/microservices-class
code .
```

VS Code se abrirá conectado a WSL automáticamente.

### Paso 4: Construir y Levantar Servicios

```bash
# Construir imágenes (primera vez o después de cambios en código)
docker compose build

# Levantar todos los servicios
docker compose up -d

# Ver logs en tiempo real
docker compose logs -f

# Ver estado de servicios
docker compose ps
```

**Salida esperada de `docker compose ps`:**
```
NAME                     STATUS              PORTS
api_gateway              Up 10 seconds       0.0.0.0:8000->8000/tcp
appointments_service     Up 10 seconds       0.0.0.0:8001->8001/tcp
notifications_service    Up 10 seconds       0.0.0.0:8002->8002/tcp
appointments_db          Up 10 seconds       0.0.0.0:5432->5432/tcp
appointments_pgadmin     Up 10 seconds       0.0.0.0:5050->80/tcp
n8n_automation           Up 10 seconds       0.0.0.0:5678->5678/tcp
```

### Paso 5: Verificar Servicios

**API Gateway:**
```bash
curl http://localhost:8000
```

**Servicio de Citas:**
```bash
curl http://localhost:8001/health
```

**Servicio de Notificaciones:**
```bash
curl http://localhost:8002/health
```

**Abrir en navegador:**
- API Gateway: http://localhost:8000
- API Docs (Swagger): http://localhost:8000/docs
- N8N: http://localhost:5678 (usuario: admin, password: admin123)
- pgAdmin: http://localhost:5050 (email: admin@admin.com, password: admin123)

### Paso 6: Verificar Base de Datos

1. **Abrir pgAdmin**: http://localhost:5050
2. **Login**:
   - Email: `admin@admin.com`
   - Password: `admin123`
3. **Agregar servidor**:
   - Click derecho en "Servers" → "Register" → "Server"
   - **General Tab**:
     - Name: `Appointments DB`
   - **Connection Tab**:
     - Host: `postgres`
     - Port: `5432`
     - Maintenance database: `appointments`
     - Username: `admin`
     - Password: `admin123`
4. **Save**
5. **Explorar**:
   - Servers → Appointments DB → Databases → appointments → Schemas → public → Tables

Deberías ver las tablas: `patients`, `doctors`, `appointments`, `notifications`

### Paso 7: Realizar Prueba End-to-End

**Crear un archivo de pruebas `test-api.http`:**

```http
### Health Check
GET http://localhost:8000/health

### Listar Doctores
GET http://localhost:8000/api/doctors

### Listar Pacientes
GET http://localhost:8000/api/patients

### Crear Cita
POST http://localhost:8000/api/appointments
Content-Type: application/json

{
  "patient_id": 1,
  "doctor_id": 1,
  "appointment_date": "2024-12-25T10:00:00",
  "reason": "Consulta general de prueba"
}

### Listar Citas
GET http://localhost:8000/api/appointments

### Obtener Cita Específica (ajustar ID)
GET http://localhost:8000/api/appointments/1
```

**Ejecutar pruebas:**
- Si instalaste REST Client en VS Code: Click en "Send Request" sobre cada prueba
- Con curl: copiar comandos del archivo

---

## Próximos Pasos

Una vez completada la instalación:

1. ✅ Leer [Documentación de Arquitectura](ARCHITECTURE.md)
2. ✅ Seguir [Guía del Instructor](TEACHING_GUIDE.md)
3. ✅ Configurar [Integración con Telegram](../n8n-workflows/README.md)

---

## Recursos Adicionales

### Documentación Oficial
- [Docker Desktop MacOS](https://docs.docker.com/desktop/install/mac-install/)
- [Docker Desktop Windows](https://docs.docker.com/desktop/install/windows-install/)
- [WSL2 Documentation](https://docs.microsoft.com/en-us/windows/wsl/)
- [VS Code Remote WSL](https://code.visualstudio.com/docs/remote/wsl)

### Comandos Útiles

**Docker:**
```bash
# Ver containers corriendo
docker ps

# Ver todos los containers (incluyendo detenidos)
docker ps -a

# Ver imágenes
docker images

# Ver uso de recursos
docker stats

# Limpiar sistema (cuidado!)
docker system prune -a
```

**Docker Compose:**
```bash
# Levantar servicios
docker compose up -d

# Ver logs
docker compose logs -f [servicio]

# Detener servicios
docker compose stop

# Detener y eliminar containers
docker compose down

# Reconstruir un servicio específico
docker compose up -d --build [servicio]

# Reiniciar un servicio
docker compose restart [servicio]
```

**WSL (solo Windows):**
```powershell
# Listar distribuciones
wsl --list

# Detener WSL
wsl --shutdown

# Actualizar WSL
wsl --update

# Ver versión
wsl --version
```

---

## Soporte

Si encuentras problemas durante la instalación:

1. Revisar sección de [Troubleshooting](#troubleshooting-común)
2. Verificar logs: `docker compose logs`
3. Consultar documentación oficial de Docker
4. Buscar el error específico en Google/Stack Overflow

---

**Última actualización**: Diciembre 2024  
**Versión**: 1.0
