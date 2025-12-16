# 🛡️ Sistema Integral de SST - Perú

Sistema de Gestión de Seguridad y Salud en el Trabajo basado en la **Ley 29783** del Perú.

## 📋 Características

- ✅ **Autenticación de usuarios** con roles (Admin, Gerente, SST, Supervisor, Trabajador)
- 📊 **Dashboard interactivo** con métricas en tiempo real
- ⚠️ **Gestión de Riesgos** con matriz de evaluación
- 🚨 **Reporte de Incidentes/Accidentes** con seguimiento
- 🔔 **Notificaciones automáticas** vía n8n webhooks
- ☁️ **Base de datos en la nube** con Supabase

## 🏗️ Estructura del Proyecto

```
proyecto_sst/
├── app.py                      # Aplicación principal
├── requirements.txt            # Dependencias
├── .env                        # Variables de entorno
├── README.md                   # Este archivo
├── supabase_setup.sql          # Script SQL para crear tablas
├── pages/
│   ├── 01_Dashboard.py         # Dashboard con gráficos
│   ├── 02_Riesgos.py           # Módulo de gestión de riesgos
│   └── 03_Incidentes.py        # Módulo de reporte de incidentes
└── utils/
    ├── __init__.py
    ├── auth.py                 # Autenticación y sesiones
    ├── db.py                   # Conexión a Supabase
    └── n8n.py                  # Integración con n8n
```

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

```bash
cd proyecto_sst
```

### 2. Crear entorno virtual (recomendado)

```bash
python -m venv venv
```

**Activar el entorno:**
- Windows: `venv\Scripts\activate`
- Linux/Mac: `source venv/bin/activate`

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar Supabase

1. Crear cuenta en [Supabase](https://supabase.com)
2. Crear un nuevo proyecto
3. Ir a **SQL Editor** y ejecutar el script `supabase_setup.sql`
4. Copiar las credenciales:
   - **URL del proyecto**: Settings → API → Project URL
   - **API Key (anon/public)**: Settings → API → anon/public key

### 5. Configurar variables de entorno

Editar el archivo `.env` con tus credenciales:

```env
SUPABASE_URL=https://tu-proyecto.supabase.co
SUPABASE_KEY=tu-clave-publica-aqui
N8N_WEBHOOK_INCIDENTE=https://tu-instancia-n8n.app/webhook/reportar-incidente
N8N_WEBHOOK_RIESGO=https://tu-instancia-n8n.app/webhook/crear-riesgo
STREAMLIT_SECRET_KEY=tu-clave-secreta-aqui
```

### 6. Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá en: **http://localhost:8501**

## 👥 Usuarios de Prueba

Después de ejecutar el script SQL, puedes usar estas credenciales:

| Email | Contraseña | Rol |
|-------|-----------|-----|
| admin@sst.com | password123 | Admin |
| supervisor@sst.com | password123 | Supervisor |
| trabajador@sst.com | password123 | Trabajador |

## 🔧 Configuración de n8n (Opcional)

Para habilitar las notificaciones automáticas:

1. Crear cuenta en [n8n.io](https://n8n.io) o instalar localmente
2. Crear dos workflows:
   - **Webhook para Incidentes**: Recibe datos y envía email/Slack
   - **Webhook para Riesgos**: Notifica al responsable de SST
3. Copiar las URLs de los webhooks al archivo `.env`

## 📊 Módulos del Sistema

### Dashboard
- Métricas principales (riesgos activos, incidentes abiertos, etc.)
- Gráficos de distribución por área
- Visualización de tendencias

### Gestión de Riesgos
- Matriz de evaluación de riesgos (Probabilidad × Severidad)
- Clasificación automática (Bajo, Medio, Alto)
- Acciones de mitigación
- Seguimiento por responsable

### Reporte de Incidentes
- Formulario de reporte con campos obligatorios
- Clasificación por tipo y gravedad
- Carga de evidencias (fotos/videos)
- Historial completo

## 🗄️ Estructura de la Base de Datos

### Tabla: usuarios
- id (UUID)
- email
- contraseña_hash
- nombre
- rol (Admin, Gerente, SST, Supervisor, Trabajador)
- area

### Tabla: riesgos
- id (UUID)
- codigo
- descripcion
- area
- puesto_trabajo
- probabilidad (1-5)
- severidad (1-5)
- nivel_riesgo
- acciones_mitigacion
- estado
- responsable_id

### Tabla: incidentes
- id (UUID)
- codigo
- titulo
- descripcion
- tipo
- area
- fecha_ocurrencia
- gravedad
- lesionados
- estado
- reportado_por_id

## 🛠️ Tecnologías Utilizadas

- **Frontend**: Streamlit 1.28.0
- **Backend**: Python 3.8+
- **Base de Datos**: Supabase (PostgreSQL)
- **Autenticación**: bcrypt
- **Visualización**: Plotly
- **Automatización**: n8n

## 📝 Notas Importantes

- Las contraseñas se almacenan hasheadas con bcrypt
- Los webhooks de n8n son opcionales (la app funciona sin ellos)
- Se recomienda cambiar las contraseñas de prueba en producción
- El sistema cumple con los requisitos de la Ley 29783 del Perú

## 🔒 Seguridad

- ✅ Contraseñas hasheadas con bcrypt
- ✅ Validación de sesiones
- ✅ Control de acceso por roles
- ✅ Variables de entorno para credenciales
- ⚠️ No subir el archivo `.env` a repositorios públicos

## 📞 Soporte

Para reportar problemas o sugerencias, contactar al equipo de desarrollo.

## 📄 Licencia

Este proyecto es de uso educativo y empresarial.

---

**Desarrollado con ❤️ para la gestión de SST en el Perú**
