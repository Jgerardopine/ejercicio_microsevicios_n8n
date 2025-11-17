# Workflows de N8N para Telegram

## 📱 Integración con Telegram

Estos workflows permiten gestionar citas médicas mediante un bot de Telegram, usando mensajes de voz o texto.

## 🔧 Configuración Inicial

### 1. Crear Bot de Telegram

1. Abrir Telegram y buscar [@BotFather](https://t.me/BotFather)
2. Enviar el comando `/newbot`
3. Seguir las instrucciones:
   - Elegir un nombre para tu bot (ej: "Citas Médicas Bot")
   - Elegir un username (debe terminar en 'bot', ej: "citas_medicas_bot")
4. Guardar el **token** que te proporciona BotFather
5. Opcional: Configurar descripción con `/setdescription`

### 2. Configurar Ngrok (para desarrollo local)

N8N necesita ser accesible desde internet para recibir webhooks de Telegram.

```bash
# Instalar ngrok
# MacOS
brew install ngrok

# Windows
# Descargar de https://ngrok.com/download

# Autenticar (crear cuenta en ngrok.com)
ngrok config add-authtoken YOUR_AUTH_TOKEN

# Crear túnel para N8N
ngrok http 5678
```

Copiar la URL HTTPS que proporciona (ej: `https://abc123.ngrok.io`)

### 3. Configurar N8N

1. Acceder a N8N: http://localhost:5678
2. Ir a **Credentials** > **Add Credential** > **Telegram API**
3. Configurar:
   - **Name**: Telegram Bot
   - **Access Token**: Token de BotFather
4. Guardar

### 4. Actualizar URL de Webhook

En `docker-compose.yml`, actualizar:
```yaml
environment:
  - WEBHOOK_URL=https://your-ngrok-url.ngrok.io/
```

Reiniciar N8N:
```bash
docker-compose restart n8n
```

## 📋 Workflows Disponibles

### 1. Agendar Cita

**Archivo**: `telegram-agendar-cita.json`

**Funcionalidad**:
- Recibe mensaje de voz o texto del paciente
- Extrae información de la cita (doctor, fecha, hora, motivo)
- Verifica disponibilidad
- Crea la cita en el sistema
- Envía confirmación al paciente

**Flujo**:
1. Telegram Trigger → Recibe mensaje
2. IF Node → Verifica si es voz o texto
3. (Si es voz) Speech-to-Text → Transcribe audio
4. AI Node → Extrae información estructurada
5. HTTP Request → Verifica disponibilidad de doctor
6. HTTP Request → Crea cita en API
7. Telegram Send → Envía confirmación

**Ejemplo de uso**:
```
Usuario: "Hola, necesito agendar una cita con el Dr. Pérez para el 15 de diciembre a las 10am"
Bot: "✅ Cita agendada exitosamente:
- Doctor: Dr. Juan Pérez
- Fecha: 15/12/2024 10:00
- ID de cita: #123"
```

### 2. Consultar Cita

**Archivo**: `telegram-consultar-cita.json`

**Funcionalidad**:
- Busca citas del paciente
- Muestra detalles de citas próximas
- Permite consultar citas por fecha

**Flujo**:
1. Telegram Trigger → Recibe consulta
2. HTTP Request → Obtiene citas del paciente
3. Function Node → Formatea información
4. Telegram Send → Envía detalles de citas

**Ejemplo de uso**:
```
Usuario: "¿Cuándo es mi próxima cita?"
Bot: "📅 Tu próxima cita:
- Doctor: Dr. Juan Pérez (Medicina General)
- Fecha: 15/12/2024 a las 10:00
- Motivo: Consulta general
- Estado: Confirmada"
```

### 3. Actualizar Cita

**Archivo**: `telegram-actualizar-cita.json`

**Funcionalidad**:
- Modifica fecha/hora de cita existente
- Actualiza motivo o notas
- Confirma cambios con el paciente

**Flujo**:
1. Telegram Trigger → Recibe solicitud de cambio
2. AI Node → Extrae ID de cita y nuevos datos
3. HTTP Request → Verifica nueva disponibilidad
4. HTTP Request → Actualiza cita
5. Telegram Send → Confirma actualización

**Ejemplo de uso**:
```
Usuario: "Necesito cambiar mi cita del 15 de diciembre al día 16 a las 3pm"
Bot: "🔄 Cita actualizada:
- Nueva fecha: 16/12/2024 15:00
- Doctor: Dr. Juan Pérez
- ¿Confirmas el cambio? (Sí/No)"
```

### 4. Cancelar Cita

**Archivo**: `telegram-cancelar-cita.json`

**Funcionalidad**:
- Cancela citas existentes
- Solicita confirmación antes de cancelar
- Notifica cancelación

**Flujo**:
1. Telegram Trigger → Recibe solicitud de cancelación
2. HTTP Request → Busca cita
3. IF Node → Confirma si el usuario está seguro
4. HTTP Request → Cancela cita
5. Telegram Send → Confirma cancelación

**Ejemplo de uso**:
```
Usuario: "Quiero cancelar mi cita del 15 de diciembre"
Bot: "⚠️ ¿Estás seguro de que deseas cancelar la cita?
- Doctor: Dr. Juan Pérez
- Fecha: 15/12/2024 10:00
Responde 'SÍ' para confirmar"

Usuario: "Sí"
Bot: "❌ Cita cancelada exitosamente"
```

## 🎨 Estructura de un Workflow

Cada workflow sigue esta estructura básica:

```
┌─────────────────┐
│ Telegram Trigger│ ← Recibe mensaje del usuario
└────────┬────────┘
         │
┌────────▼────────┐
│ Validación      │ ← Verifica formato y datos
└────────┬────────┘
         │
┌────────▼────────┐
│ Procesamiento   │ ← Lógica de negocio
└────────┬────────┘
         │
┌────────▼────────┐
│ HTTP Request    │ ← Llama a API de microservicios
└────────┬────────┘
         │
┌────────▼────────┐
│ Telegram Send   │ ← Responde al usuario
└─────────────────┘
```

## 📥 Importar Workflows

1. Acceder a N8N: http://localhost:5678
2. Click en **Import from File**
3. Seleccionar archivo JSON del workflow
4. Configurar credenciales de Telegram
5. **Activar** el workflow (toggle en la esquina superior)

## 🔐 Configuración de Seguridad

### Verificar Usuario de Telegram

Agregar nodo de verificación al inicio de cada workflow:

```javascript
// Function Node: Verificar Usuario
const allowedUsers = ['123456789', '987654321']; // IDs de Telegram
const userId = $json.message.from.id.toString();

if (!allowedUsers.includes(userId)) {
  return [{
    json: {
      blocked: true,
      message: "No tienes autorización para usar este bot"
    }
  }];
}

return [{
  json: {
    blocked: false,
    userId: userId
  }
}];
```

## 🧪 Pruebas

### Probar Workflow Manualmente

1. En N8N, abrir el workflow
2. Click en **Execute Workflow**
3. Simular datos de entrada
4. Verificar cada nodo

### Probar desde Telegram

1. Buscar tu bot en Telegram
2. Enviar mensaje: `/start`
3. Enviar comando de prueba
4. Verificar respuesta

### Verificar Logs

```bash
# Ver logs de N8N
docker-compose logs -f n8n

# Ver logs de API Gateway
docker-compose logs -f api-gateway

# Ver logs de servicio de citas
docker-compose logs -f appointments-service
```

## 🎯 Comandos del Bot

Configurar comandos en BotFather:

```
/start - Iniciar bot
/help - Ver comandos disponibles
/agendar - Agendar nueva cita
/miscitas - Ver mis citas
/cancelar - Cancelar una cita
/ayuda - Obtener ayuda
```

Enviar a BotFather:
```
/setcommands
```

## 🔄 Actualizar Workflows

Después de modificar un workflow:

1. Guardar cambios en N8N
2. Exportar workflow actualizado
3. Reemplazar archivo JSON en `n8n-workflows/`
4. Commit cambios a Git

## 🐛 Troubleshooting

### Webhook no recibe mensajes

1. Verificar que ngrok está corriendo
2. Verificar URL en N8N settings
3. Revisar que el workflow está **activado**
4. Verificar logs: `docker-compose logs n8n`

### Error de autenticación Telegram

1. Verificar token en credenciales
2. Regenerar token en BotFather si es necesario
3. Actualizar credencial en N8N

### Timeout en llamadas a API

1. Verificar que los servicios están corriendo
2. Aumentar timeout en nodo HTTP Request
3. Revisar logs de servicios

## 📚 Recursos Adicionales

- [Documentación N8N](https://docs.n8n.io/)
- [Telegram Bot API](https://core.telegram.org/bots/api)
- [Ngrok Documentation](https://ngrok.com/docs)

---

**Nota**: Los workflows incluidos son ejemplos educativos. En producción, agregar validaciones adicionales, manejo de errores robusto y seguridad apropiada.
