# 🔄 Guía Completa de Integración n8n con Streamlit

## 📖 ¿Qué es n8n?

**n8n** es una herramienta de automatización de flujos de trabajo (workflow automation) que te permite conectar diferentes aplicaciones y servicios sin necesidad de programar.

En este proyecto, n8n se usa para:
- 📧 Enviar notificaciones por email cuando se reporta un incidente
- 💬 Enviar mensajes a Slack cuando se crea un riesgo alto
- ✅ Crear tareas automáticas en sistemas de gestión
- 🔔 Alertar a diferentes equipos según la gravedad

---

## 🏗️ Arquitectura de la Integración

```
┌─────────────────┐         ┌──────────────┐         ┌─────────────────┐
│   STREAMLIT     │ ─HTTP─→ │     n8n      │ ─────→  │   Slack/Email   │
│   (Frontend)    │         │  (Webhooks)  │         │  Notificaciones │
└─────────────────┘         └──────────────┘         └─────────────────┘
        │                           │
        ↓                           ↓
┌─────────────────┐         ┌──────────────┐
│    SUPABASE     │         │   Todoist    │
│   (Base Datos)  │         │   (Tareas)   │
└─────────────────┘         └──────────────┘
```

### Flujo de Trabajo:

1. **Usuario reporta un incidente** en Streamlit
2. **Streamlit guarda** el incidente en Supabase
3. **Streamlit envía** los datos a n8n mediante un webhook (HTTP POST)
4. **n8n recibe** los datos y ejecuta el workflow:
   - Evalúa la gravedad
   - Envía notificaciones por email/Slack
   - Crea tareas automáticas
   - Registra logs

---

## 🚀 Paso 1: Instalar n8n

### Opción A: Instalación Local (Desarrollo)

```bash
# Instalar n8n globalmente
npm install -g n8n

# Iniciar n8n
n8n start
```

n8n se ejecutará en: **http://localhost:5678**

### Opción B: Docker (Recomendado)

```bash
# Crear carpeta para datos persistentes
mkdir n8n_data

# Ejecutar n8n en Docker
docker run -it --rm \
  --name n8n \
  -p 5678:5678 \
  -v ${PWD}/n8n_data:/home/node/.n8n \
  n8nio/n8n
```

### Opción C: n8n Cloud (Producción)

1. Ve a https://n8n.io/cloud
2. Crea una cuenta gratuita
3. Tendrás una URL como: `https://tu-usuario.app.n8n.cloud`

---

## 📥 Paso 2: Importar los Workflows

### 2.1. Accede a n8n

Abre tu navegador en: **http://localhost:5678** (o tu URL de n8n Cloud)

### 2.2. Importar Workflow de Incidentes

1. En n8n, haz clic en **"+ Workflow"** (arriba a la derecha)
2. Haz clic en el menú **"..."** → **"Import from File"**
3. Selecciona el archivo: `n8n_workflows/01_workflow_incidentes.json`
4. El workflow se cargará automáticamente

### 2.3. Importar Workflow de Riesgos

Repite el proceso con: `n8n_workflows/02_workflow_riesgos.json`

---

## 🔗 Paso 3: Configurar los Webhooks

### 3.1. Obtener la URL del Webhook

Una vez importado el workflow:

1. Haz clic en el nodo **"Webhook Incidente"** (o "Webhook Riesgo")
2. Verás algo como:

```
Production URL: https://tu-instancia.n8n.cloud/webhook/reportar-incidente
Test URL: https://tu-instancia.n8n.cloud/webhook-test/reportar-incidente
```

3. **Copia la Production URL**

### 3.2. Actualizar el archivo .env

Abre tu archivo `.env` y actualiza las URLs:

```env
# Reemplaza con tus URLs reales de n8n
N8N_WEBHOOK_INCIDENTE=https://tu-instancia.n8n.cloud/webhook/reportar-incidente
N8N_WEBHOOK_RIESGO=https://tu-instancia.n8n.cloud/webhook/crear-riesgo
```

**⚠️ IMPORTANTE:** Si usas n8n local, las URLs serán:
```env
N8N_WEBHOOK_INCIDENTE=http://localhost:5678/webhook/reportar-incidente
N8N_WEBHOOK_RIESGO=http://localhost:5678/webhook/crear-riesgo
```

### 3.3. Activar los Workflows

En n8n, asegúrate de **activar** cada workflow:
- Haz clic en el switch **"Inactive"** → **"Active"** (arriba a la derecha)

---

## 🧪 Paso 4: Probar la Integración

### 4.1. Prueba Manual con curl

Antes de probar desde Streamlit, verifica que n8n funciona:

```bash
# Probar webhook de incidente
curl -X POST https://tu-instancia.n8n.cloud/webhook/reportar-incidente \
  -H "Content-Type: application/json" \
  -d '{
    "codigo": "INC-TEST-001",
    "titulo": "Prueba de Incidente",
    "descripcion": "Esto es una prueba",
    "tipo": "Incidente",
    "area": "Producción",
    "gravedad": "Grave",
    "lesionados": 0,
    "reportado_por": "Admin"
  }'
```

**Respuesta esperada:**
```json
{
  "success": true,
  "message": "Notificación enviada correctamente",
  "codigo": "INC-TEST-001"
}
```

### 4.2. Prueba desde Streamlit

1. **Reinicia Streamlit** para que cargue las nuevas URLs del `.env`:
   ```bash
   # Detén Streamlit (Ctrl+C) y vuelve a ejecutar:
   streamlit run app.py
   ```

2. **Inicia sesión** en la app
3. **Ve al módulo de Incidentes**
4. **Reporta un incidente de prueba**
5. **Verifica en n8n** que el workflow se ejecutó:
   - Ve a n8n → **"Executions"** (panel izquierdo)
   - Deberías ver una ejecución reciente con estado "Success"

---

## 🔧 Paso 5: Configurar Notificaciones (Opcional)

Los workflows incluyen nodos para Slack, Email y Todoist. Para que funcionen:

### 📧 Configurar Email (SMTP)

1. En n8n, haz clic en el nodo **"Email Gerencia"**
2. Haz clic en **"Create New Credential"**
3. Ingresa tus datos SMTP:
   ```
   Host: smtp.gmail.com (para Gmail)
   Port: 587
   User: tu-email@gmail.com
   Password: tu-contraseña-de-aplicación
   ```

**Para Gmail:**
- Activa la verificación en 2 pasos
- Genera una "Contraseña de aplicación" en: https://myaccount.google.com/apppasswords

### 💬 Configurar Slack

1. Ve a https://api.slack.com/apps
2. Crea una nueva app
3. Activa **"Incoming Webhooks"**
4. Copia el Webhook URL
5. En n8n, configura el nodo de Slack con esa URL

### ✅ Configurar Todoist (Opcional)

1. Ve a https://todoist.com/app/settings/integrations
2. Copia tu API Token
3. En n8n, configura el nodo de Todoist con el token

---

## 📊 Cómo Funciona el Código

### En `utils/n8n.py`:

```python
def disparar_webhook_incidente(datos_incidente):
    webhook_url = os.getenv('N8N_WEBHOOK_INCIDENTE')  # Lee la URL del .env
    try:
        # Envía los datos a n8n mediante HTTP POST
        response = requests.post(webhook_url, json=datos_incidente, timeout=10)
        return response.status_code == 200
    except Exception as e:
        st.error(f"Error al notificar: {str(e)}")
        return False
```

### En `pages/03_Incidentes.py`:

```python
# Cuando el usuario reporta un incidente:
datos = {
    'codigo': f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
    'titulo': titulo,
    'descripcion': descripcion,
    # ... más datos
}

# 1. Guardar en Supabase
crear_incidente(db, datos)

# 2. Notificar a n8n
disparar_webhook_incidente(datos)  # ← Aquí se envía a n8n
```

---

## 🎯 Workflows Incluidos

### 1️⃣ Workflow de Incidentes (`01_workflow_incidentes.json`)

**Flujo:**
```
Webhook → ¿Es Grave? 
           ├─ SÍ → Slack (Urgente) → Email Gerencia → Crear Tarea → Response
           └─ NO → Slack (Normal) → Email SST → Response
```

**Qué hace:**
- Recibe el incidente desde Streamlit
- Evalúa si es "Grave" o "Muy Grave"
- Si es grave: notifica a gerencia y crea tarea urgente
- Si es normal: solo notifica al equipo SST

### 2️⃣ Workflow de Riesgos (`02_workflow_riesgos.json`)

**Flujo:**
```
Webhook → ¿Es Riesgo Alto?
           ├─ SÍ → Slack (Alto) → Email Gerencia → Crear Tarea (7 días) → Response
           └─ NO → Slack (Normal) → Email SST → Response
```

**Qué hace:**
- Recibe el riesgo desde Streamlit
- Evalúa si el nivel es "Alto" (🔴)
- Si es alto: alerta a gerencia con plazo de 7 días
- Si es medio/bajo: solo registra en el canal de SST

---

## 🐛 Solución de Problemas

### ❌ Error: "Connection refused"

**Causa:** n8n no está ejecutándose o la URL es incorrecta

**Solución:**
1. Verifica que n8n esté corriendo: `http://localhost:5678`
2. Revisa las URLs en el `.env`
3. Si usas n8n local, usa `http://localhost:5678/webhook/...`

### ❌ Error: "Webhook not found"

**Causa:** El workflow no está activo o la ruta es incorrecta

**Solución:**
1. En n8n, verifica que el workflow esté **"Active"** (switch verde)
2. Verifica que la ruta del webhook coincida con la del `.env`

### ❌ No llegan notificaciones

**Causa:** Las credenciales de Slack/Email no están configuradas

**Solución:**
1. En n8n, haz clic en cada nodo de notificación
2. Configura las credenciales (SMTP, Slack, etc.)
3. Guarda y reactiva el workflow

### ⚠️ Streamlit no envía a n8n

**Causa:** El `.env` no se recargó

**Solución:**
1. Detén Streamlit (Ctrl+C)
2. Vuelve a ejecutar: `streamlit run app.py`
3. Verifica que las URLs estén correctas en `.env`

---

## 🎓 Resumen Rápido

### Para empezar rápidamente:

1. **Instala n8n:**
   ```bash
   npm install -g n8n
   n8n start
   ```

2. **Importa workflows:**
   - Abre http://localhost:5678
   - Importa `01_workflow_incidentes.json`
   - Importa `02_workflow_riesgos.json`

3. **Copia las URLs de webhook** y pégalas en `.env`

4. **Activa los workflows** en n8n

5. **Reinicia Streamlit:**
   ```bash
   streamlit run app.py
   ```

6. **¡Prueba reportando un incidente!**

---

## 📚 Recursos Adicionales

- **Documentación n8n:** https://docs.n8n.io
- **Comunidad n8n:** https://community.n8n.io
- **Ejemplos de workflows:** https://n8n.io/workflows

---

## ✅ Checklist de Configuración

- [ ] n8n instalado y corriendo
- [ ] Workflows importados en n8n
- [ ] Workflows activados (switch verde)
- [ ] URLs de webhook copiadas al `.env`
- [ ] Streamlit reiniciado
- [ ] Prueba manual con curl exitosa
- [ ] Prueba desde Streamlit exitosa
- [ ] (Opcional) Credenciales de email configuradas
- [ ] (Opcional) Credenciales de Slack configuradas

---

**¿Necesitas ayuda?** Revisa la sección de "Solución de Problemas" o pregunta en la comunidad de n8n.
