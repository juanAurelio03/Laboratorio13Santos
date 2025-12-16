# 🔧 Guía de Configuración: n8n con Telegram y Gmail

## 📋 Resumen de Cambios

Los 3 workflows ahora usan:
- ✅ **Telegram** en lugar de Slack
- ✅ **Gmail OAuth2** en lugar de SMTP genérico

---

## 🤖 Paso 1: Configurar Telegram Bot

### 1.1 Crear el Bot

1. Abre Telegram y busca: **@BotFather**
2. Envía el comando: `/newbot`
3. Sigue las instrucciones:
   - Nombre del bot: `SST Alertas Bot`
   - Username: `tu_empresa_sst_bot` (debe terminar en `_bot`)
4. **Guarda el Token** que te da (ejemplo: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`)

### 1.2 Obtener tu Chat ID

**Opción A: Chat personal**
1. Envía un mensaje a tu bot (cualquier mensaje)
2. Abre en navegador: `https://api.telegram.org/bot<TU_TOKEN>/getUpdates`
3. Busca `"chat":{"id":123456789}` - ese es tu Chat ID

**Opción B: Grupo**
1. Crea un grupo en Telegram
2. Agrega tu bot al grupo
3. Envía un mensaje en el grupo
4. Abre: `https://api.telegram.org/bot<TU_TOKEN>/getUpdates`
5. Busca el Chat ID (será negativo, ej: `-987654321`)

### 1.3 Configurar en n8n

1. En n8n, ve a **Credentials** → **New**
2. Busca **Telegram**
3. Ingresa:
   - **Access Token**: El token del BotFather
   - **Chat ID**: El ID que obtuviste
4. **Test** y **Save**

---

## 📧 Paso 2: Configurar Gmail OAuth2

### 2.1 Crear Proyecto en Google Cloud

1. Ve a: https://console.cloud.google.com
2. Crea un nuevo proyecto: `SST-n8n`
3. Habilita la API de Gmail:
   - **APIs & Services** → **Enable APIs**
   - Busca "Gmail API" → **Enable**

### 2.2 Crear Credenciales OAuth2

1. Ve a **APIs & Services** → **Credentials**
2. Click **Create Credentials** → **OAuth client ID**
3. Si es primera vez, configura **OAuth consent screen**:
   - User Type: **External**
   - App name: `SST Notifications`
   - User support email: tu email
   - Developer contact: tu email
   - **Save and Continue**
   - Scopes: No agregues nada, **Save and Continue**
   - Test users: Agrega tu email de Gmail
   - **Save and Continue**

4. Vuelve a **Credentials** → **Create Credentials** → **OAuth client ID**
5. Application type: **Web application**
6. Name: `n8n Gmail`
7. **Authorized redirect URIs**: 
   - Si usas n8n local: `http://localhost:5678/rest/oauth2-credential/callback`
   - Si usas n8n cloud: `https://tu-instancia.app.n8n.cloud/rest/oauth2-credential/callback`
8. **Create**
9. **Guarda**:
   - Client ID
   - Client Secret

### 2.3 Configurar en n8n

1. En n8n, ve a **Credentials** → **New**
2. Busca **Gmail OAuth2**
3. Ingresa:
   - **Client ID**: El que copiaste
   - **Client Secret**: El que copiaste
4. Click **Connect my account**
5. Autoriza el acceso en Google
6. **Save**

---

## 📥 Paso 3: Importar Workflows Actualizados

1. En n8n, elimina los workflows antiguos con Slack (opcional)
2. Importa los 3 nuevos workflows:
   - `incidente_registrado.json`
   - `alerta_epp_vencimiento.json`
   - `recordatorio_capacitacion.json`

3. Para cada workflow:
   - Abre el workflow
   - Haz click en cada nodo de **Telegram**
   - Selecciona tus credenciales de Telegram
   - Haz click en cada nodo de **Gmail**
   - Selecciona tus credenciales de Gmail OAuth2
   - **Save** el workflow
   - **Activa** el workflow (switch verde)

---

## ⚙️ Paso 4: Configurar Supabase (Solo para workflows Cron)

Los workflows de **EPP** y **Capacitaciones** necesitan conectarse a Supabase.

### 4.1 Obtener Credenciales de Supabase

1. Ve a tu proyecto en Supabase
2. **Settings** → **Database**
3. Copia:
   - **Host**: `db.xxxxxxxxxxxxx.supabase.co`
   - **Database name**: `postgres`
   - **Port**: `5432`
   - **User**: `postgres`
   - **Password**: Tu contraseña de Supabase

### 4.2 Configurar en n8n

1. En n8n, ve a **Credentials** → **New**
2. Busca **Postgres**
3. Ingresa:
   - **Host**: El host de Supabase
   - **Database**: `postgres`
   - **User**: `postgres`
   - **Password**: Tu contraseña
   - **Port**: `5432`
   - **SSL**: Activado
4. **Test** y **Save**

### 4.3 Asignar Credenciales

1. Abre `alerta_epp_vencimiento.json`
2. Haz click en los nodos **PostgreSQL**
3. Selecciona tus credenciales de Supabase
4. **Save**

5. Repite para `recordatorio_capacitacion.json`

---

## ✅ Paso 5: Probar los Workflows

### Probar Incidentes (Webhook)

1. En Streamlit, reporta un incidente de prueba
2. Verifica que llegue:
   - ✅ Mensaje en Telegram
   - ✅ Email en Gmail
3. Revisa en n8n → **Executions** que se ejecutó correctamente

### Probar EPP (Cron - Manual)

1. En n8n, abre `alerta_epp_vencimiento.json`
2. Click en **Execute Workflow** (botón play)
3. Verifica que:
   - ✅ Consulta la base de datos
   - ✅ Genera el mensaje
   - ✅ Envía a Telegram
   - ✅ Envía a Gmail

### Probar Capacitaciones (Cron - Manual)

1. En n8n, abre `recordatorio_capacitacion.json`
2. Click en **Execute Workflow**
3. Verifica el flujo completo

---

## 📊 Resumen de Credenciales Necesarias

| Servicio | Credencial | Usado en |
|----------|-----------|----------|
| **Telegram** | Bot Token + Chat ID | Los 3 workflows |
| **Gmail** | OAuth2 (Client ID + Secret) | Los 3 workflows |
| **Supabase** | PostgreSQL (Host + Password) | Solo EPP y Capacitaciones |

---

## 🎯 Checklist Final

- [ ] Bot de Telegram creado
- [ ] Chat ID obtenido
- [ ] Credenciales Telegram configuradas en n8n
- [ ] Proyecto Google Cloud creado
- [ ] Gmail API habilitada
- [ ] OAuth2 configurado
- [ ] Credenciales Gmail configuradas en n8n
- [ ] Credenciales Supabase configuradas en n8n (opcional)
- [ ] 3 workflows importados
- [ ] Credenciales asignadas a cada nodo
- [ ] Workflows activados
- [ ] Pruebas realizadas

---

## ❓ Problemas Comunes

### "Telegram: Unauthorized"
- Verifica que el Token sea correcto
- Asegúrate de haber enviado un mensaje al bot primero

### "Gmail: Invalid grant"
- Reconecta la cuenta en las credenciales
- Verifica que el email esté en "Test users" en Google Cloud

### "Postgres: Connection refused"
- Verifica el host de Supabase
- Asegúrate de que SSL esté activado
- Verifica la contraseña

---

## 🎉 ¡Listo!

Ahora tus workflows envían notificaciones por:
- 📱 **Telegram** (instantáneo)
- 📧 **Gmail** (formal)

Sin necesidad de Slack ni configuraciones SMTP complejas.
