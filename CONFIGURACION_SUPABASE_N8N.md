# 🔧 Configuración de Supabase en n8n

## ✅ Ventajas de usar nodos nativos de Supabase

Los workflows ahora usan **nodos nativos de Supabase** en lugar de PostgreSQL genérico:

- ✅ Más fácil de configurar
- ✅ Solo necesitas URL y API Key (no credenciales de base de datos)
- ✅ Más seguro (usa la API de Supabase)
- ✅ No necesitas configurar SSL ni puertos

---

## 📋 Paso 1: Obtener Credenciales de Supabase

1. Ve a tu proyecto en Supabase: https://supabase.com
2. Ve a **Settings** → **API**
3. Copia estos dos valores:
   - **Project URL**: `https://xxxxxxxxxxxxx.supabase.co`
   - **anon public key**: `eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...` (clave larga)

---

## 🔧 Paso 2: Configurar Credenciales en n8n

1. Abre n8n (http://localhost:5678 o tu instancia cloud)
2. Ve a **Credentials** (menú lateral)
3. Click en **New** → Busca **Supabase**
4. Ingresa:
   - **Host**: Tu Project URL (ejemplo: `https://xxxxx.supabase.co`)
   - **Service Role Secret**: Tu `anon public` key
5. Click **Save**

---

## 📥 Paso 3: Importar y Configurar Workflows

### 3.1 Importar workflows actualizados

1. En n8n, importa (o reimporta) estos workflows:
   - `alerta_epp_vencimiento.json`
   - `recordatorio_capacitacion.json`

### 3.2 Asignar credenciales

Para cada workflow:

1. Abre el workflow
2. Haz click en cada nodo **Supabase** (los que tienen consultas SQL)
3. En el panel derecho, selecciona tus credenciales de Supabase
4. Haz lo mismo con los nodos de **Telegram** y **Gmail**
5. **Save** el workflow
6. **Activa** el workflow (switch verde arriba a la derecha)

---

## ✅ Paso 4: Probar los Workflows

### Probar EPP (Manual)

1. Abre `alerta_epp_vencimiento.json`
2. Click en **Execute Workflow** (botón play arriba)
3. Verifica que:
   - ✅ Consulta Supabase correctamente
   - ✅ Genera el mensaje
   - ✅ Envía a Telegram
   - ✅ Envía a Gmail

### Probar Capacitaciones (Manual)

1. Abre `recordatorio_capacitacion.json`
2. Click en **Execute Workflow**
3. Verifica el flujo completo

---

## 🎯 Resumen de Credenciales

| Servicio | Qué necesitas | Dónde obtenerlo |
|----------|---------------|-----------------|
| **Supabase** | Project URL + anon key | Supabase → Settings → API |
| **Telegram** | Bot Token + Chat ID | @BotFather en Telegram |
| **Gmail** | OAuth2 Client ID + Secret | Google Cloud Console |

---

## ⚙️ Configuración de Supabase (Opcional)

### Habilitar Row Level Security (RLS)

Si tienes RLS activado en tus tablas, asegúrate de:

1. Usar el **service_role** key en lugar del **anon** key
2. O configurar políticas RLS que permitan lectura desde la API

### Verificar que las tablas existan

Asegúrate de haber ejecutado el script `crear_tablas.sql` en Supabase para crear:
- `epp`
- `capacitaciones`
- `capacitacion_asistentes`
- `usuarios`

---

## ❓ Problemas Comunes

### "Supabase: Invalid API key"
- Verifica que copiaste el **anon public** key completo
- Asegúrate de que no haya espacios al inicio o final

### "Supabase: relation does not exist"
- Ejecuta el script `crear_tablas.sql` en Supabase
- Verifica que las tablas existan en el SQL Editor

### "No data returned"
- Es normal si no hay EPP por vencer o capacitaciones programadas
- Agrega datos de prueba en Streamlit

---

## 🎉 ¡Listo!

Ahora tus workflows usan **nodos nativos de Supabase**, que son:
- ✅ Más simples de configurar
- ✅ Más seguros
- ✅ Más fáciles de mantener

Solo necesitas la URL y API key de Supabase, sin configuraciones complejas de PostgreSQL.
