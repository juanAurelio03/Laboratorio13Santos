# 🔔 Guía de Configuración de Workflows n8n

## 📋 Workflows Incluidos

### 1. Workflow de Incidentes (`01_workflow_incidentes.json`)
**Funcionalidad:**
- Recibe notificaciones de incidentes desde Streamlit
- Clasifica por gravedad (Grave/Muy Grave vs Normal)
- Envía notificaciones a Slack
- Envía emails según gravedad:
  - **Grave/Muy Grave**: Email a Gerencia
  - **Normal**: Email a SST

**Trigger:** Webhook POST en `/webhook/reportar-incidente`

### 2. Workflow de Riesgos (`02_workflow_riesgos.json`)
**Funcionalidad:**
- Recibe notificaciones de riesgos desde Streamlit
- Clasifica por nivel (Alto vs Medio/Bajo)
- Envía notificaciones a Slack
- Envía emails según nivel
- **Riesgo Alto**: Crea tarea automática en Todoist con fecha límite de 7 días

**Trigger:** Webhook POST en `/webhook/crear-riesgo`

---

## 🚀 Instalación en n8n

### Opción 1: n8n Cloud (Recomendado)

1. **Crear cuenta en n8n.io**
   - Ir a [https://n8n.io](https://n8n.io)
   - Crear cuenta gratuita
   - Acceder al dashboard

2. **Importar Workflow de Incidentes**
   - Click en "Add workflow" → "Import from File"
   - Seleccionar `01_workflow_incidentes.json`
   - Click en "Import"

3. **Importar Workflow de Riesgos**
   - Repetir el proceso con `02_workflow_riesgos.json`

4. **Obtener URLs de Webhooks**
   - Abrir cada workflow
   - Click en el nodo "Webhook"
   - Copiar la "Production URL"
   - Ejemplo: `https://tu-instancia.app.n8n.cloud/webhook/reportar-incidente`

5. **Actualizar .env en Streamlit**
   ```env
   N8N_WEBHOOK_INCIDENTE=https://tu-instancia.app.n8n.cloud/webhook/reportar-incidente
   N8N_WEBHOOK_RIESGO=https://tu-instancia.app.n8n.cloud/webhook/crear-riesgo
   ```

### Opción 2: n8n Self-Hosted (Docker)

1. **Instalar n8n con Docker**
   ```bash
   docker run -it --rm \
     --name n8n \
     -p 5678:5678 \
     -v ~/.n8n:/home/node/.n8n \
     n8nio/n8n
   ```

2. **Acceder a n8n**
   - Abrir navegador en `http://localhost:5678`
   - Crear cuenta de administrador

3. **Importar workflows** (mismo proceso que Opción 1)

4. **Configurar túnel público (ngrok)**
   ```bash
   ngrok http 5678
   ```
   - Copiar URL pública (ejemplo: `https://abc123.ngrok.io`)
   - Usar en webhooks: `https://abc123.ngrok.io/webhook/reportar-incidente`

---

## ⚙️ Configuración de Credenciales

### 1. Slack (Opcional pero recomendado)

**Crear App de Slack:**
1. Ir a [https://api.slack.com/apps](https://api.slack.com/apps)
2. Click en "Create New App" → "From scratch"
3. Nombre: "SST Notificaciones"
4. Seleccionar workspace

**Configurar Permisos:**
1. En "OAuth & Permissions"
2. Agregar scopes:
   - `chat:write`
   - `chat:write.public`
3. Click en "Install to Workspace"
4. Copiar "Bot User OAuth Token"

**Configurar en n8n:**
1. En n8n, ir a "Credentials"
2. Click en "Add Credential" → "Slack OAuth2 API"
3. Pegar el token
4. Guardar

**Crear canales en Slack:**
- `#incidentes-sst`
- `#riesgos-sst`

### 2. Email (SMTP)

**Opción A: Gmail**
1. Habilitar "Contraseñas de aplicaciones" en Google Account
2. Generar contraseña de aplicación

**Configurar en n8n:**
- Host: `smtp.gmail.com`
- Port: `587`
- User: `tu-email@gmail.com`
- Password: `contraseña-de-aplicacion`
- Secure: `true`

**Opción B: Outlook/Office365**
- Host: `smtp.office365.com`
- Port: `587`
- User: `tu-email@empresa.com`
- Password: `tu-contraseña`

**Opción C: SendGrid (Recomendado para producción)**
- Host: `smtp.sendgrid.net`
- Port: `587`
- User: `apikey`
- Password: `tu-api-key-de-sendgrid`

### 3. Todoist (Opcional - solo para Riesgos Altos)

1. Ir a [https://todoist.com/app/settings/integrations](https://todoist.com/app/settings/integrations)
2. Copiar "API Token"
3. En n8n: Credentials → Add → Todoist API
4. Pegar token

---

## 🔧 Personalización de Workflows

### Cambiar Emails Destinatarios

**En el workflow JSON, buscar:**
```json
"toEmail": "gerencia@tuempresa.com"
```

**Reemplazar con:**
```json
"toEmail": "tu-email-real@empresa.com"
```

### Cambiar Canales de Slack

**Buscar:**
```json
"channel": "#incidentes-sst"
```

**Reemplazar con tu canal:**
```json
"channel": "#tu-canal"
```

### Modificar Condiciones de Gravedad

**Para incidentes, buscar el nodo "¿Es Grave?":**
```json
"value2": "Grave"
```

**Agregar más condiciones si necesitas.**

### Cambiar Días de Vencimiento de Tareas

**En el nodo "Crear Tarea (Alto)", buscar:**
```json
"dueDate": "={{new Date(Date.now() + 7*24*60*60*1000).toISOString()}}"
```

**Cambiar `7` por el número de días deseado.**

---

## 🧪 Pruebas

### Probar Webhook de Incidentes

**Con curl:**
```bash
curl -X POST https://tu-instancia.app.n8n.cloud/webhook/reportar-incidente \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "INC-TEST001",
    "titulo": "Prueba de incidente",
    "tipo": "Incidente",
    "area": "Producción",
    "gravedad": "Grave",
    "lesionados": 0,
    "descripcion": "Esto es una prueba",
    "fecha_ocurrencia": "2025-01-25T10:00:00"
  }'
```

**Respuesta esperada:**
```json
{
  "success": true,
  "message": "Notificación enviada correctamente",
  "codigo": "INC-TEST001"
}
```

### Probar Webhook de Riesgos

**Con curl:**
```bash
curl -X POST https://tu-instancia.app.n8n.cloud/webhook/crear-riesgo \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "RG-TEST001",
    "descripcion": "Prueba de riesgo alto",
    "area": "Almacén",
    "puesto_trabajo": "Almacenero",
    "probabilidad": 5,
    "severidad": 5,
    "nivel_riesgo": "🔴 Alto",
    "acciones_mitigacion": "Implementar medidas urgentes"
  }'
```

---

## 📊 Flujo de Datos

### Workflow de Incidentes

```
Streamlit (Reporte) 
    ↓
Webhook n8n
    ↓
¿Es Grave/Muy Grave?
    ↓                    ↓
   SÍ                   NO
    ↓                    ↓
Slack (Canal)      Slack (Canal)
    ↓                    ↓
Email Gerencia     Email SST
    ↓                    ↓
    Response ←──────────┘
```

### Workflow de Riesgos

```
Streamlit (Crear Riesgo)
    ↓
Webhook n8n
    ↓
¿Es Riesgo Alto?
    ↓                    ↓
   SÍ                   NO
    ↓                    ↓
Slack (Canal)      Slack (Canal)
    ↓                    ↓
Email Gerencia     Email SST
    ↓                    ↓
Crear Tarea              ↓
(Todoist)                ↓
    ↓                    ↓
    Response ←──────────┘
```

---

## 🔒 Seguridad

### Mejores Prácticas:

1. **Usar HTTPS**: Siempre usar URLs HTTPS para webhooks
2. **Autenticación**: Agregar header de autenticación (opcional)
3. **Validación**: Validar datos recibidos en el webhook
4. **Rate Limiting**: Configurar límites de requests en n8n
5. **Logs**: Revisar logs regularmente en n8n

### Agregar Autenticación (Avanzado)

**En el nodo Webhook, agregar:**
```json
"authentication": "headerAuth",
"headerAuth": {
  "name": "X-API-Key",
  "value": "tu-clave-secreta-123"
}
```

**En Streamlit (utils/n8n.py), modificar:**
```python
headers = {
    "Content-Type": "application/json",
    "X-API-Key": "tu-clave-secreta-123"
}
response = requests.post(webhook_url, json=datos, headers=headers, timeout=10)
```

---

## 📈 Monitoreo

### Ver Ejecuciones en n8n:
1. Ir a "Executions" en el menú
2. Ver historial de ejecuciones
3. Click en cada ejecución para ver detalles
4. Revisar errores si los hay

### Logs de Slack:
- Revisar mensajes en canales `#incidentes-sst` y `#riesgos-sst`

### Logs de Email:
- Revisar bandeja de entrada de destinatarios

---

## ❌ Solución de Problemas

### Error: "Webhook not found"
- Verificar que el workflow esté **activo** (toggle en ON)
- Verificar la URL del webhook

### Error: "Slack authentication failed"
- Verificar token de Slack
- Verificar que el bot esté en el canal

### Error: "Email sending failed"
- Verificar credenciales SMTP
- Verificar que el puerto sea correcto (587 o 465)
- Verificar firewall/antivirus

### No llegan notificaciones
- Verificar que los workflows estén activos
- Probar con curl para aislar el problema
- Revisar logs en n8n → Executions

---

## 🎯 Alternativas Simples

Si no quieres configurar Slack/Todoist, puedes:

1. **Solo Email**: Eliminar nodos de Slack y Todoist
2. **Solo Slack**: Eliminar nodos de Email
3. **Webhook Simple**: Solo recibir y responder (sin notificaciones)

**Ejemplo de webhook mínimo:**
```json
{
  "nodes": [
    {
      "name": "Webhook",
      "type": "n8n-nodes-base.webhook",
      "parameters": {
        "path": "test"
      }
    },
    {
      "name": "Response",
      "type": "n8n-nodes-base.respondToWebhook",
      "parameters": {
        "responseBody": "{\"success\": true}"
      }
    }
  ]
}
```

---

## 📞 Recursos

- **Documentación n8n**: [https://docs.n8n.io](https://docs.n8n.io)
- **Comunidad n8n**: [https://community.n8n.io](https://community.n8n.io)
- **Templates**: [https://n8n.io/workflows](https://n8n.io/workflows)

---

**¡Listo! Tus workflows de n8n están configurados** 🎉
