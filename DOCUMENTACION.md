# 📚 Documentación Técnica - Sistema SST

## 🏗️ Arquitectura del Sistema

### Diagrama de Componentes

```
┌─────────────────────────────────────────────────────────┐
│                    USUARIO (Navegador)                   │
└────────────────────┬────────────────────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────────────────────┐
│              STREAMLIT (Frontend + Backend)              │
│  ┌─────────────┐  ┌──────────────┐  ┌────────────────┐ │
│  │   app.py    │  │    pages/    │  │     utils/     │ │
│  │  (Principal)│  │  Dashboard   │  │   auth.py      │ │
│  │             │  │  Riesgos     │  │   db.py        │ │
│  │             │  │  Incidentes  │  │   n8n.py       │ │
│  └─────────────┘  └──────────────┘  └────────────────┘ │
└────────────────────┬────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        ▼                         ▼
┌──────────────────┐    ┌──────────────────┐
│    SUPABASE      │    │       n8n        │
│   (PostgreSQL)   │    │   (Webhooks)     │
│                  │    │                  │
│  • usuarios      │    │  • Notificaciones│
│  • riesgos       │    │  • Emails        │
│  • incidentes    │    │  • Integraciones │
└──────────────────┘    └──────────────────┘
```

## 📦 Módulos del Sistema

### 1. app.py (Aplicación Principal)
**Responsabilidades:**
- Configuración inicial de Streamlit
- Gestión de sesiones de usuario
- Enrutamiento entre páginas
- Renderizado del menú lateral

**Flujo:**
1. Verificar si existe sesión activa
2. Si no → Mostrar página de login
3. Si sí → Mostrar menú según rol del usuario
4. Renderizar página seleccionada

### 2. utils/auth.py (Autenticación)
**Funciones principales:**
- `hash_password(password)`: Hashea contraseñas con bcrypt
- `verify_password(password, hash_pwd)`: Verifica contraseñas
- `login_page()`: Renderiza formulario de login
- `logout()`: Cierra sesión y limpia estado
- `check_session()`: Valida sesión activa

**Seguridad:**
- Contraseñas hasheadas con bcrypt (salt rounds: 12)
- Sesiones almacenadas en `st.session_state`
- Validación en cada página protegida

### 3. utils/db.py (Base de Datos)
**Funciones principales:**
- `init_supabase()`: Inicializa cliente de Supabase
- `get_riesgos(db, area=None)`: Obtiene lista de riesgos
- `crear_riesgo(db, datos)`: Inserta nuevo riesgo
- `get_incidentes(db, estado=None)`: Obtiene incidentes
- `crear_incidente(db, datos)`: Inserta nuevo incidente

**Conexión:**
- Cliente Supabase con credenciales de `.env`
- Queries con filtros opcionales
- Ordenamiento por fecha descendente

### 4. utils/n8n.py (Notificaciones)
**Funciones principales:**
- `disparar_webhook_incidente(datos)`: Envía datos de incidente a n8n
- `disparar_webhook_riesgo(datos)`: Envía datos de riesgo a n8n

**Características:**
- Timeout de 10 segundos
- Manejo de errores con mensajes al usuario
- Opcional (no bloquea funcionalidad principal)

### 5. pages/01_Dashboard.py
**Características:**
- Métricas en tiempo real (4 KPIs principales)
- Gráficos con Plotly:
  - Distribución de riesgos por área (pie chart)
  - Incidentes por gravedad (bar chart)
- Datos actualizados desde Supabase

### 6. pages/02_Riesgos.py
**Características:**
- Formulario de creación de riesgos
- Matriz de evaluación (Probabilidad × Severidad)
- Clasificación automática:
  - 🟢 Bajo: 1-6 puntos
  - 🟡 Medio: 7-12 puntos
  - 🔴 Alto: 13-25 puntos
- Tabla de riesgos registrados
- Notificación a n8n al crear riesgo

### 7. pages/03_Incidentes.py
**Características:**
- Formulario de reporte de incidentes
- Campos: título, tipo, área, fecha, gravedad, descripción
- Carga de evidencias (fotos/videos)
- Contador de lesionados
- Historial de incidentes
- Notificación a n8n al reportar

## 🗄️ Esquema de Base de Datos

### Tabla: usuarios
```sql
- id: UUID (PK)
- email: VARCHAR(255) UNIQUE
- contraseña_hash: TEXT
- nombre: VARCHAR(255)
- rol: ENUM('Admin', 'Gerente', 'SST', 'Supervisor', 'Trabajador')
- area: VARCHAR(100)
- activo: BOOLEAN
- created_at: TIMESTAMP
- updated_at: TIMESTAMP
```

### Tabla: riesgos
```sql
- id: UUID (PK)
- codigo: VARCHAR(50) UNIQUE
- descripcion: TEXT
- area: VARCHAR(100)
- puesto_trabajo: VARCHAR(100)
- probabilidad: INTEGER (1-5)
- severidad: INTEGER (1-5)
- nivel_riesgo: VARCHAR(50)
- acciones_mitigacion: TEXT
- estado: ENUM('pendiente', 'en_proceso', 'completado', 'cancelado')
- responsable_id: UUID (FK → usuarios)
- created_at: TIMESTAMP
- updated_at: TIMESTAMP
```

### Tabla: incidentes
```sql
- id: UUID (PK)
- codigo: VARCHAR(50) UNIQUE
- titulo: VARCHAR(255)
- descripcion: TEXT
- tipo: ENUM('Accidente', 'Incidente', 'Cuasi-accidente')
- area: VARCHAR(100)
- fecha_ocurrencia: TIMESTAMP
- gravedad: ENUM('Leve', 'Moderada', 'Grave', 'Muy Grave')
- lesionados: INTEGER
- estado: ENUM('abierto', 'en_investigacion', 'cerrado')
- reportado_por_id: UUID (FK → usuarios)
- investigador_id: UUID (FK → usuarios)
- foto_url: TEXT
- video_url: TEXT
- created_at: TIMESTAMP
- updated_at: TIMESTAMP
```

## 🔐 Control de Acceso por Roles

| Rol | Dashboard | Riesgos | Incidentes | Perfil |
|-----|-----------|---------|------------|--------|
| Admin | ✅ | ✅ | ✅ | ✅ |
| Gerente | ✅ | ✅ | ✅ | ✅ |
| SST | ✅ | ✅ | ✅ | ✅ |
| Supervisor | ✅ | ✅ | ✅ | ✅ |
| Trabajador | ❌ | ❌ | ✅ | ✅ |

## 🔄 Flujos de Trabajo

### Flujo: Login de Usuario
```
1. Usuario ingresa email y contraseña
2. Sistema consulta tabla usuarios en Supabase
3. Verifica hash de contraseña con bcrypt
4. Si es válido:
   - Crea sesión en st.session_state
   - Redirige a dashboard o menú según rol
5. Si no es válido:
   - Muestra mensaje de error
```

### Flujo: Crear Riesgo
```
1. Usuario completa formulario
2. Sistema calcula nivel de riesgo (P × S)
3. Genera código único (RG-YYYYMMDDHHMMSS)
4. Inserta en tabla riesgos
5. Dispara webhook a n8n (opcional)
6. Muestra confirmación
7. Actualiza tabla de riesgos
```

### Flujo: Reportar Incidente
```
1. Usuario completa formulario
2. Genera código único (INC-YYYYMMDDHHMMSS)
3. Inserta en tabla incidentes
4. Dispara webhook a n8n (opcional)
5. Muestra confirmación con código
6. Actualiza historial
```

## 🔧 Variables de Entorno

```env
SUPABASE_URL          # URL del proyecto Supabase
SUPABASE_KEY          # API Key pública (anon)
N8N_WEBHOOK_INCIDENTE # URL del webhook para incidentes
N8N_WEBHOOK_RIESGO    # URL del webhook para riesgos
STREAMLIT_SECRET_KEY  # Clave secreta para sesiones
```

## 📊 Métricas y KPIs

### Dashboard Principal
1. **Riesgos Activos**: COUNT(riesgos WHERE estado != 'completado')
2. **Incidentes Abiertos**: COUNT(incidentes WHERE estado = 'abierto')
3. **Acciones Pendientes**: (Hardcoded - puede integrarse)
4. **EPP Vencidos**: (Hardcoded - puede integrarse)

## 🚀 Mejoras Futuras

### Corto Plazo
- [ ] Carga real de fotos/videos a Supabase Storage
- [ ] Filtros avanzados en tablas
- [ ] Exportación a Excel/PDF
- [ ] Notificaciones en la app

### Mediano Plazo
- [ ] Módulo de capacitaciones
- [ ] Control de EPP (equipos de protección)
- [ ] Inspecciones programadas
- [ ] Reportes estadísticos avanzados

### Largo Plazo
- [ ] App móvil (React Native)
- [ ] Integración con sistemas ERP
- [ ] Machine Learning para predicción de riesgos
- [ ] Geolocalización de incidentes

## 🧪 Testing

### Pruebas Manuales Recomendadas
1. Login con credenciales válidas/inválidas
2. Crear riesgo con diferentes niveles
3. Reportar incidente de cada tipo
4. Verificar persistencia en Supabase
5. Probar navegación entre páginas
6. Cerrar sesión y verificar redirección

### Datos de Prueba
Ver archivo `supabase_setup.sql` sección "DATOS DE PRUEBA"

## 📞 Soporte y Mantenimiento

### Logs
- Streamlit muestra errores en consola
- Supabase tiene logs en Dashboard → Logs

### Backup
- Supabase hace backups automáticos
- Exportar datos: Dashboard → Database → Export

### Actualización
```bash
pip install --upgrade streamlit supabase
```

---

**Última actualización:** 2025-01-25
