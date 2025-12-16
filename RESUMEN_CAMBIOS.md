# 📋 Resumen de Reorganización del Proyecto SST

## ✅ Cambios Realizados

### 🔄 Workflows n8n Creados

Se crearon 3 nuevos workflows de automatización:

1. **`incidente_registrado.json`**
   - Notificaciones automáticas cuando se registra un incidente
   - Diferencia entre incidentes Muy Graves, Graves y Normales
   - Envía alertas a Slack y Email según gravedad
   - Notifica a gerencia en casos críticos

2. **`alerta_epp_vencimiento.json`**
   - Ejecuta diariamente a las 8 AM
   - Verifica EPP por vencer (próximos 7 días)
   - Identifica EPP vencidos
   - Envía reportes automáticos por Slack y Email
   - Alerta urgente a gerencia si hay EPP vencidos

3. **`recordatorio_capacitacion.json`**
   - Ejecuta semanalmente (lunes 9 AM)
   - Lista capacitaciones programadas (próximas 2 semanas)
   - Envía recordatorios individuales 72h antes
   - Notifica cupos disponibles

### 📄 Páginas Streamlit Creadas

Se crearon 5 nuevas páginas completas:

#### 1. **04_Inspecciones.py** 🔍
- Registrar nuevas inspecciones de seguridad
- Checklist de verificación (orden, limpieza, EPP, equipos)
- Historial con filtros por área y tipo
- Estadísticas de cumplimiento
- Subida de fotos de evidencia

#### 2. **05_Capacitaciones.py** 📚
- Programar nuevas capacitaciones (solo Admin/SST)
- Inscripción de usuarios a capacitaciones
- Gestión de asistentes y cupos
- Control de asistencia
- Certificados (placeholder)

#### 3. **06_EPP.py** 🦺
- Inventario completo de EPP
- Registro de nuevos EPP
- Alertas de vencimiento (vencidos y próximos a vencer)
- Renovación y baja de EPP
- Reportes por tipo y área
- Asignación de responsables

#### 4. **07_Documental.py** 📁
- Repositorio de documentos SST
- Categorización (Políticas, Procedimientos, IPERC, etc.)
- Control de versiones
- Búsqueda y filtros
- Gestión de vigencia
- Subida de archivos (PDF, Word, Excel, imágenes)

#### 5. **08_Reportes.py** 📊
**¡CON GENERACIÓN DE PDF!**
- Reporte de Incidentes (PDF)
- Matriz de Riesgos (PDF)
- Reportes personalizados
- Filtros por fecha, gravedad, área
- Estadísticas generales del sistema
- Descarga directa de PDFs

### 🔧 Modificaciones en Archivos Existentes

#### `app.py`
- ✅ Menú actualizado con todas las nuevas páginas
- ✅ Navegación diferenciada por roles:
  - **Admin/Gerente/SST/Supervisor**: Acceso completo
  - **Trabajadores**: Acceso limitado (Reportar Incidente, Mis Capacitaciones)

#### `requirements.txt`
- Agregar: `reportlab==4.0.7` (para generación de PDFs)

---

## 📂 Estructura Final del Proyecto

```
proyecto_sst/
├── app.py (✅ ACTUALIZADO)
├── requirements.txt (agregar reportlab)
├── .env
│
├── n8n_workflows/
│   ├── incidente_registrado.json (✅ NUEVO)
│   ├── alerta_epp_vencimiento.json (✅ NUEVO)
│   ├── recordatorio_capacitacion.json (✅ NUEVO)
│   ├── 01_workflow_incidentes.json (anterior)
│   └── 02_workflow_riesgos.json (anterior)
│
├── pages/
│   ├── 01_Dashboard.py
│   ├── 02_Riesgos.py
│   ├── 03_Incidentes.py
│   ├── 04_Inspecciones.py (✅ NUEVO)
│   ├── 05_Capacitaciones.py (✅ NUEVO)
│   ├── 06_EPP.py (✅ NUEVO)
│   ├── 07_Documental.py (✅ NUEVO)
│   ├── 08_Reportes.py (✅ NUEVO - CON PDF)
│   └── 99_Diagnostico.py
│
└── utils/
    ├── auth.py
    ├── db.py
    └── n8n.py
```

---

## 🗄️ Tablas de Base de Datos Necesarias

Para que todo funcione, necesitas estas tablas en Supabase:

### Tablas Existentes:
- ✅ `usuarios`
- ✅ `riesgos`
- ✅ `incidentes`

### Tablas Nuevas Requeridas:

```sql
-- Tabla de Inspecciones
CREATE TABLE inspecciones (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    tipo TEXT NOT NULL,
    area TEXT NOT NULL,
    fecha_inspeccion DATE NOT NULL,
    inspector TEXT NOT NULL,
    hallazgos TEXT,
    nivel_cumplimiento INTEGER,
    requiere_accion BOOLEAN DEFAULT FALSE,
    accion_correctiva TEXT,
    plazo_accion DATE,
    checklist TEXT,
    inspector_id BIGINT REFERENCES usuarios(id),
    estado TEXT DEFAULT 'completada',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Capacitaciones
CREATE TABLE capacitaciones (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    titulo TEXT NOT NULL,
    tema TEXT NOT NULL,
    descripcion TEXT,
    fecha_programada DATE NOT NULL,
    hora_inicio TIME NOT NULL,
    hora_fin TIME NOT NULL,
    instructor TEXT NOT NULL,
    lugar TEXT,
    modalidad TEXT,
    cupo_maximo INTEGER,
    obligatoria BOOLEAN DEFAULT TRUE,
    materiales TEXT,
    estado TEXT DEFAULT 'programada',
    creado_por_id BIGINT REFERENCES usuarios(id),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Asistentes a Capacitaciones
CREATE TABLE capacitacion_asistentes (
    id BIGSERIAL PRIMARY KEY,
    capacitacion_id BIGINT REFERENCES capacitaciones(id),
    usuario_id BIGINT REFERENCES usuarios(id),
    estado TEXT DEFAULT 'inscrito',
    certificado_url TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(capacitacion_id, usuario_id)
);

-- Tabla de EPP
CREATE TABLE epp (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    nombre TEXT NOT NULL,
    tipo TEXT NOT NULL,
    marca TEXT,
    modelo TEXT,
    area TEXT NOT NULL,
    cantidad INTEGER DEFAULT 1,
    fecha_adquisicion DATE,
    fecha_vencimiento DATE NOT NULL,
    responsable_id BIGINT REFERENCES usuarios(id),
    observaciones TEXT,
    estado TEXT DEFAULT 'activo',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Documentos
CREATE TABLE documentos (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL,
    version TEXT DEFAULT '1.0',
    descripcion TEXT,
    fecha_subida TIMESTAMP DEFAULT NOW(),
    fecha_vigencia DATE,
    requiere_revision BOOLEAN DEFAULT FALSE,
    frecuencia_revision TEXT,
    tags TEXT,
    formato TEXT,
    tamaño_kb INTEGER,
    estado TEXT DEFAULT 'vigente',
    subido_por_id BIGINT REFERENCES usuarios(id),
    url_archivo TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);
```

---

## 🚀 Instrucciones de Instalación

### 1. Instalar Dependencias

```bash
pip install reportlab==4.0.7
```

O actualiza tu `requirements.txt`:
```
streamlit==1.28.0
supabase==2.3.5
python-dotenv==1.0.0
requests==2.31.0
pandas==2.1.1
plotly==5.18.0
bcrypt==4.0.1
reportlab==4.0.7
```

### 2. Crear Tablas en Supabase

1. Ve a tu proyecto en Supabase
2. Abre el SQL Editor
3. Ejecuta los scripts SQL de arriba

### 3. Importar Workflows en n8n

1. Abre n8n (http://localhost:5678 o tu instancia cloud)
2. Importa cada archivo JSON:
   - `incidente_registrado.json`
   - `alerta_epp_vencimiento.json`
   - `recordatorio_capacitacion.json`
3. Activa los workflows

### 4. Ejecutar la Aplicación

```bash
streamlit run app.py
```

---

## 🎯 Funcionalidades Principales

### Para Administradores/SST:
- ✅ Gestión completa de riesgos e incidentes
- ✅ Programar y gestionar capacitaciones
- ✅ Control de inventario de EPP
- ✅ Realizar inspecciones de seguridad
- ✅ Gestión documental
- ✅ **Generar reportes en PDF**

### Para Supervisores:
- ✅ Reportar incidentes
- ✅ Registrar inspecciones
- ✅ Ver capacitaciones
- ✅ Consultar EPP

### Para Trabajadores:
- ✅ Reportar incidentes
- ✅ Inscribirse en capacitaciones
- ✅ Ver su perfil

---

## 📊 Reportes PDF Disponibles

1. **Reporte de Incidentes**
   - Filtros por fecha y gravedad
   - Resumen ejecutivo
   - Detalle completo de cada incidente

2. **Matriz de Riesgos**
   - Clasificación por nivel (Alto/Medio/Bajo)
   - Resumen estadístico
   - Acciones de mitigación

3. **Reportes Personalizados** (próximamente)
   - Selección de módulos
   - Períodos personalizados

---

## ⚠️ Notas Importantes

1. **Workflows n8n**: Los workflows de n8n requieren configurar credenciales de Slack, Email (SMTP) y Todoist para funcionar completamente.

2. **Almacenamiento de Archivos**: La funcionalidad de subida de archivos en Documental requiere configurar Supabase Storage.

3. **Generación de PDFs**: Funciona de inmediato con reportlab. Los PDFs se generan en memoria y se descargan directamente.

4. **Roles y Permisos**: El sistema respeta los roles definidos en la tabla `usuarios`.

---

## 🎉 ¡Listo!

Tu sistema SST ahora está completo con:
- ✅ 8 módulos funcionales
- ✅ 3 workflows de automatización
- ✅ Generación de reportes PDF
- ✅ Gestión integral de SST según Ley 29783

**¡Disfruta tu sistema de gestión SST!** 🛡️
