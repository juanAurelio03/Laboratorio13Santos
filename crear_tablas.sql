-- ============================================
-- SCRIPT SQL PARA CREAR TABLAS NUEVAS EN SUPABASE
-- Sistema SST - Seguridad y Salud en el Trabajo
-- ============================================

-- Tabla de Inspecciones de Seguridad
CREATE TABLE IF NOT EXISTS inspecciones (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    tipo TEXT NOT NULL,
    area TEXT NOT NULL,
    fecha_inspeccion DATE NOT NULL,
    inspector TEXT NOT NULL,
    hallazgos TEXT,
    nivel_cumplimiento INTEGER CHECK (nivel_cumplimiento >= 0 AND nivel_cumplimiento <= 100),
    requiere_accion BOOLEAN DEFAULT FALSE,
    accion_correctiva TEXT,
    plazo_accion DATE,
    checklist TEXT,
    inspector_id UUID REFERENCES usuarios(id),
    estado TEXT DEFAULT 'completada',
    created_at TIMESTAMP DEFAULT NOW()
);

-- Índices para inspecciones
CREATE INDEX idx_inspecciones_area ON inspecciones(area);
CREATE INDEX idx_inspecciones_fecha ON inspecciones(fecha_inspeccion);
CREATE INDEX idx_inspecciones_estado ON inspecciones(estado);

-- ============================================

-- Tabla de Capacitaciones
CREATE TABLE IF NOT EXISTS capacitaciones (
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
    modalidad TEXT CHECK (modalidad IN ('Presencial', 'Virtual', 'Híbrida')),
    cupo_maximo INTEGER CHECK (cupo_maximo > 0),
    obligatoria BOOLEAN DEFAULT TRUE,
    materiales TEXT,
    estado TEXT DEFAULT 'programada' CHECK (estado IN ('programada', 'completada', 'cancelada')),
    creado_por_id UUID REFERENCES usuarios(id),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Índices para capacitaciones
CREATE INDEX idx_capacitaciones_fecha ON capacitaciones(fecha_programada);
CREATE INDEX idx_capacitaciones_estado ON capacitaciones(estado);
CREATE INDEX idx_capacitaciones_tema ON capacitaciones(tema);

-- ============================================

-- Tabla de Asistentes a Capacitaciones
CREATE TABLE IF NOT EXISTS capacitacion_asistentes (
    id BIGSERIAL PRIMARY KEY,
    capacitacion_id BIGINT REFERENCES capacitaciones(id) ON DELETE CASCADE,
    usuario_id UUID REFERENCES usuarios(id) ON DELETE CASCADE,
    estado TEXT DEFAULT 'inscrito' CHECK (estado IN ('inscrito', 'asistio', 'no_asistio')),
    certificado_url TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    UNIQUE(capacitacion_id, usuario_id)
);

-- Índices para asistentes
CREATE INDEX idx_asistentes_capacitacion ON capacitacion_asistentes(capacitacion_id);
CREATE INDEX idx_asistentes_usuario ON capacitacion_asistentes(usuario_id);

-- ============================================

-- Tabla de EPP (Equipos de Protección Personal)
CREATE TABLE IF NOT EXISTS epp (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    nombre TEXT NOT NULL,
    tipo TEXT NOT NULL CHECK (tipo IN ('Casco', 'Guantes', 'Lentes', 'Botas', 'Arnés', 'Respirador', 'Protector Auditivo', 'Chaleco', 'Mascarilla', 'Otro')),
    marca TEXT,
    modelo TEXT,
    area TEXT NOT NULL,
    cantidad INTEGER DEFAULT 1 CHECK (cantidad > 0),
    fecha_adquisicion DATE,
    fecha_vencimiento DATE NOT NULL,
    responsable_id UUID REFERENCES usuarios(id),
    observaciones TEXT,
    estado TEXT DEFAULT 'activo' CHECK (estado IN ('activo', 'vencido', 'en_mantenimiento', 'dado_de_baja')),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Índices para EPP
CREATE INDEX idx_epp_tipo ON epp(tipo);
CREATE INDEX idx_epp_area ON epp(area);
CREATE INDEX idx_epp_vencimiento ON epp(fecha_vencimiento);
CREATE INDEX idx_epp_estado ON epp(estado);

-- ============================================

-- Tabla de Documentos
CREATE TABLE IF NOT EXISTS documentos (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT UNIQUE NOT NULL,
    nombre TEXT NOT NULL,
    categoria TEXT NOT NULL CHECK (categoria IN ('Políticas SST', 'Procedimientos', 'Instructivos', 'Registros', 'Certificados', 'Normativa Legal', 'IPERC', 'Planes de Emergencia', 'Auditorías', 'Otro')),
    version TEXT DEFAULT '1.0',
    descripcion TEXT,
    fecha_subida TIMESTAMP DEFAULT NOW(),
    fecha_vigencia DATE,
    requiere_revision BOOLEAN DEFAULT FALSE,
    frecuencia_revision TEXT CHECK (frecuencia_revision IN ('Mensual', 'Trimestral', 'Semestral', 'Anual', NULL)),
    tags TEXT,
    formato TEXT,
    tamaño_kb INTEGER,
    estado TEXT DEFAULT 'vigente' CHECK (estado IN ('vigente', 'vencido', 'en_revision')),
    subido_por_id UUID REFERENCES usuarios(id),
    url_archivo TEXT,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Índices para documentos
CREATE INDEX idx_documentos_categoria ON documentos(categoria);
CREATE INDEX idx_documentos_estado ON documentos(estado);
CREATE INDEX idx_documentos_vigencia ON documentos(fecha_vigencia);

-- ============================================

-- Comentarios en las tablas
COMMENT ON TABLE inspecciones IS 'Registro de inspecciones de seguridad realizadas';
COMMENT ON TABLE capacitaciones IS 'Programación y gestión de capacitaciones SST';
COMMENT ON TABLE capacitacion_asistentes IS 'Control de asistencia a capacitaciones';
COMMENT ON TABLE epp IS 'Inventario de Equipos de Protección Personal';
COMMENT ON TABLE documentos IS 'Repositorio de documentación SST';

-- ============================================

-- Políticas de seguridad RLS (Row Level Security) - OPCIONAL
-- Descomentar si deseas habilitar RLS

/*
ALTER TABLE inspecciones ENABLE ROW LEVEL SECURITY;
ALTER TABLE capacitaciones ENABLE ROW LEVEL SECURITY;
ALTER TABLE capacitacion_asistentes ENABLE ROW LEVEL SECURITY;
ALTER TABLE epp ENABLE ROW LEVEL SECURITY;
ALTER TABLE documentos ENABLE ROW LEVEL SECURITY;

-- Políticas de ejemplo (ajustar según necesidades)
CREATE POLICY "Usuarios pueden ver inspecciones" ON inspecciones
    FOR SELECT USING (true);

CREATE POLICY "Solo admin puede insertar inspecciones" ON inspecciones
    FOR INSERT WITH CHECK (auth.uid() IN (SELECT id FROM usuarios WHERE rol IN ('Admin', 'SST')));
*/

-- ============================================

-- Verificación de tablas creadas
SELECT 
    table_name,
    (SELECT COUNT(*) FROM information_schema.columns WHERE table_name = t.table_name) as columnas
FROM information_schema.tables t
WHERE table_schema = 'public' 
AND table_name IN ('inspecciones', 'capacitaciones', 'capacitacion_asistentes', 'epp', 'documentos')
ORDER BY table_name;

-- ============================================
-- FIN DEL SCRIPT
-- ============================================
