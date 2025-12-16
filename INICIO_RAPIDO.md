# 🚀 Guía de Inicio Rápido - Sistema SST

## Pasos para ejecutar la aplicación

### 1️⃣ Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2️⃣ Configurar Supabase

1. Ve a [https://supabase.com](https://supabase.com) y crea una cuenta
2. Crea un nuevo proyecto
3. Ve a **SQL Editor** (icono de base de datos en el menú lateral)
4. Copia y pega todo el contenido del archivo `supabase_setup.sql`
5. Haz clic en **Run** para ejecutar el script
6. Verifica que se crearon las tablas en **Table Editor**

### 3️⃣ Obtener credenciales de Supabase

1. Ve a **Settings** → **API**
2. Copia:
   - **Project URL** (ejemplo: https://abcdefgh.supabase.co)
   - **anon/public key** (clave larga que empieza con "eyJ...")

### 4️⃣ Configurar archivo .env

Edita el archivo `.env` y reemplaza con tus datos:

```env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
N8N_WEBHOOK_INCIDENTE=https://tu-instancia-n8n.app/webhook/reportar-incidente
N8N_WEBHOOK_RIESGO=https://tu-instancia-n8n.app/webhook/crear-riesgo
STREAMLIT_SECRET_KEY=mi-clave-secreta-123
```

**Nota:** Los webhooks de n8n son opcionales. Si no los tienes, déjalos como están.

### 5️⃣ Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en: **http://localhost:8501**

### 6️⃣ Iniciar sesión

Usa una de estas credenciales de prueba:

| Usuario | Contraseña | Rol |
|---------|-----------|-----|
| admin@sst.com | password123 | Admin |
| supervisor@sst.com | password123 | Supervisor |
| trabajador@sst.com | password123 | Trabajador |

## ✅ Verificación

Si todo está correcto, deberías ver:
- ✅ Pantalla de login
- ✅ Dashboard con métricas
- ✅ Módulos de Riesgos e Incidentes funcionando

## ❌ Solución de problemas

### Error: "No module named 'supabase'"
```bash
pip install supabase
```

### Error: "SUPABASE_URL is None"
- Verifica que el archivo `.env` esté en la raíz del proyecto
- Asegúrate de haber guardado los cambios en `.env`

### Error: "Invalid API key"
- Verifica que copiaste la clave correcta (anon/public)
- No uses la clave "service_role" (es privada)

### Error al hacer login
- Verifica que ejecutaste el script SQL completo
- Revisa que las tablas existan en Supabase

## 📞 ¿Necesitas ayuda?

Revisa el archivo `README.md` para documentación completa.

---

**¡Listo! Ya puedes usar el Sistema SST** 🛡️
