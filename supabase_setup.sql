-- ============================================
-- SCRIPT DE CONFIGURACIÓN DE BASE DE DATOS
-- Sistema SST - Supabase
-- ============================================

-- 1. TABLA DE USUARIOS
CREATE TABLE IF NOT EXISTS usuarios (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    contraseña_hash TEXT NOT NULL,
    nombre VARCHAR(255) NOT NULL,
    rol VARCHAR(50) NOT NULL CHECK (rol IN ('Admin', 'Gerente', 'SST', 'Supervisor', 'Trabajador')),
    area VARCHAR(100) NOT NULL,
    activo BOOLEAN DEFAULT true,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 2. TABLA DE RIESGOS
CREATE TABLE IF NOT EXISTS riesgos (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    codigo VARCHAR(50) UNIQUE NOT NULL,
    descripcion TEXT NOT NULL,
    area VARCHAR(100) NOT NULL,
    puesto_trabajo VARCHAR(100),
    probabilidad INTEGER NOT NULL CHECK (probabilidad BETWEEN 1 AND 5),
    severidad INTEGER NOT NULL CHECK (severidad BETWEEN 1 AND 5),
    nivel_riesgo VARCHAR(50) NOT NULL,
    acciones_mitigacion TEXT,
    estado VARCHAR(50) DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'en_proceso', 'completado', 'cancelado')),
    responsable_id UUID REFERENCES usuarios(id),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 3. TABLA DE INCIDENTES
CREATE TABLE IF NOT EXISTS incidentes (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    codigo VARCHAR(50) UNIQUE NOT NULL,
    titulo VARCHAR(255) NOT NULL,
    descripcion TEXT NOT NULL,
    tipo VARCHAR(50) NOT NULL CHECK (tipo IN ('Accidente', 'Incidente', 'Cuasi-accidente')),
    area VARCHAR(100) NOT NULL,
    fecha_ocurrencia TIMESTAMP WITH TIME ZONE NOT NULL,
    gravedad VARCHAR(50) NOT NULL CHECK (gravedad IN ('Leve', 'Moderada', 'Grave', 'Muy Grave')),
    lesionados INTEGER DEFAULT 0,
    estado VARCHAR(50) DEFAULT 'abierto' CHECK (estado IN ('abierto', 'en_investigacion', 'cerrado')),
    reportado_por_id UUID REFERENCES usuarios(id),
    investigador_id UUID REFERENCES usuarios(id),
    foto_url TEXT,
    video_url TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- 4. ÍNDICES PARA MEJORAR RENDIMIENTO
CREATE INDEX idx_riesgos_area ON riesgos(area);
CREATE INDEX idx_riesgos_estado ON riesgos(estado);
CREATE INDEX idx_riesgos_responsable ON riesgos(responsable_id);
CREATE INDEX idx_incidentes_area ON incidentes(area);
CREATE INDEX idx_incidentes_estado ON incidentes(estado);
CREATE INDEX idx_incidentes_fecha ON incidentes(fecha_ocurrencia);
CREATE INDEX idx_incidentes_reportado ON incidentes(reportado_por_id);

-- 5. FUNCIÓN PARA ACTUALIZAR updated_at AUTOMÁTICAMENTE
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

-- 6. TRIGGERS PARA ACTUALIZAR updated_at
CREATE TRIGGER update_usuarios_updated_at BEFORE UPDATE ON usuarios
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_riesgos_updated_at BEFORE UPDATE ON riesgos
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

CREATE TRIGGER update_incidentes_updated_at BEFORE UPDATE ON incidentes
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();

-- ============================================
-- DATOS DE PRUEBA
-- ============================================

-- INSERTAR USUARIOS DE PRUEBA
-- Nota: Las contraseñas están hasheadas con bcrypt
-- Contraseña original para todos: "password123"

INSERT INTO usuarios (email, contraseña_hash, nombre, rol, area) VALUES
('admin@sst.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIxKTZn0hG', 'Administrador SST', 'Admin', 'Administración'),
('gerente@sst.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIxKTZn0hG', 'Gerente General', 'Gerente', 'Gerencia'),
('sst@sst.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIxKTZn0hG', 'Responsable SST', 'SST', 'Seguridad'),
('supervisor@sst.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIxKTZn0hG', 'Supervisor Producción', 'Supervisor', 'Producción'),
('trabajador@sst.com', '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYIxKTZn0hG', 'Juan Pérez', 'Trabajador', 'Producción')
ON CONFLICT (email) DO NOTHING;

-- INSERTAR RIESGOS DE EJEMPLO
INSERT INTO riesgos (codigo, descripcion, area, puesto_trabajo, probabilidad, severidad, nivel_riesgo, acciones_mitigacion, estado, responsable_id) VALUES
('RG-20250101001', 'Caída de objetos desde altura en almacén', 'Almacén', 'Almacenero', 4, 4, '🔴 Alto', 'Instalar redes de protección y señalización', 'pendiente', (SELECT id FROM usuarios WHERE email = 'sst@sst.com')),
('RG-20250101002', 'Exposición a ruido en área de producción', 'Producción', 'Operario', 5, 3, '🔴 Alto', 'Proveer protectores auditivos y capacitación', 'en_proceso', (SELECT id FROM usuarios WHERE email = 'sst@sst.com')),
('RG-20250101003', 'Posturas inadecuadas en oficina', 'Oficina', 'Administrativo', 3, 2, '🟢 Bajo', 'Capacitación en ergonomía y pausas activas', 'completado', (SELECT id FROM usuarios WHERE email = 'sst@sst.com')),
('RG-20250101004', 'Contacto con superficies calientes', 'Mantenimiento', 'Técnico', 3, 4, '🟡 Medio', 'Uso obligatorio de guantes térmicos', 'pendiente', (SELECT id FROM usuarios WHERE email = 'supervisor@sst.com'))
ON CONFLICT (codigo) DO NOTHING;

-- INSERTAR INCIDENTES DE EJEMPLO
INSERT INTO incidentes (codigo, titulo, descripcion, tipo, area, fecha_ocurrencia, gravedad, lesionados, estado, reportado_por_id) VALUES
('INC-20250101001', 'Corte menor en mano derecha', 'Trabajador sufrió corte al manipular herramienta sin guantes', 'Accidente', 'Producción', '2025-01-15 10:30:00', 'Leve', 1, 'cerrado', (SELECT id FROM usuarios WHERE email = 'trabajador@sst.com')),
('INC-20250101002', 'Derrame de líquido en pasillo', 'Se derramó aceite en pasillo principal, se limpió inmediatamente', 'Incidente', 'Producción', '2025-01-18 14:15:00', 'Moderada', 0, 'cerrado', (SELECT id FROM usuarios WHERE email = 'supervisor@sst.com')),
('INC-20250101003', 'Casi caída desde escalera', 'Trabajador resbaló en escalera pero se sostuvo a tiempo', 'Cuasi-accidente', 'Almacén', '2025-01-20 09:00:00', 'Moderada', 0, 'en_investigacion', (SELECT id FROM usuarios WHERE email = 'trabajador@sst.com'))
ON CONFLICT (codigo) DO NOTHING;

-- ============================================
-- POLÍTICAS DE SEGURIDAD (Row Level Security)
-- ============================================

-- Habilitar RLS en todas las tablas
ALTER TABLE usuarios ENABLE ROW LEVEL SECURITY;
ALTER TABLE riesgos ENABLE ROW LEVEL SECURITY;
ALTER TABLE incidentes ENABLE ROW LEVEL SECURITY;

-- Política: Todos pueden leer usuarios (para login)
CREATE POLICY "Usuarios públicos para lectura" ON usuarios
    FOR SELECT USING (true);

-- Política: Todos pueden leer riesgos
CREATE POLICY "Riesgos públicos para lectura" ON riesgos
    FOR SELECT USING (true);

-- Política: Todos pueden insertar riesgos
CREATE POLICY "Permitir inserción de riesgos" ON riesgos
    FOR INSERT WITH CHECK (true);

-- Política: Todos pueden actualizar riesgos
CREATE POLICY "Permitir actualización de riesgos" ON riesgos
    FOR UPDATE USING (true);

-- Política: Todos pueden leer incidentes
CREATE POLICY "Incidentes públicos para lectura" ON incidentes
    FOR SELECT USING (true);

-- Política: Todos pueden insertar incidentes
CREATE POLICY "Permitir inserción de incidentes" ON incidentes
    FOR INSERT WITH CHECK (true);

-- Política: Todos pueden actualizar incidentes
CREATE POLICY "Permitir actualización de incidentes" ON incidentes
    FOR UPDATE USING (true);

-- ============================================
-- SCRIPT COMPLETADO
-- ============================================

-- Verificar que todo se creó correctamente
SELECT 'Tablas creadas correctamente' AS status;
SELECT COUNT(*) AS total_usuarios FROM usuarios;
SELECT COUNT(*) AS total_riesgos FROM riesgos;
SELECT COUNT(*) AS total_incidentes FROM incidentes;
