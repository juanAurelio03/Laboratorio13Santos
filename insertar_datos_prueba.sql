-- ============================================
-- SCRIPT DE DATOS DE PRUEBA PARA SISTEMA SST
-- Inserta aproximadamente 50 registros en todas las tablas
-- ============================================

-- NOTA IMPORTANTE: 
-- Este script asume que ya tienes usuarios creados en la tabla 'usuarios'
-- Reemplaza los UUIDs de ejemplo con los UUIDs reales de tus usuarios

-- ============================================
-- VARIABLES DE USUARIOS (REEMPLAZAR CON TUS UUIDs REALES)
-- ============================================
-- Para obtener los UUIDs de tus usuarios, ejecuta:
-- SELECT id, nombre, email FROM usuarios;
-- Luego reemplaza los valores abajo con tus UUIDs reales

-- Ejemplo de UUIDs (DEBES REEMPLAZARLOS):
-- Usuario Admin: '11111111-1111-1111-1111-111111111111'
-- Usuario SST: '22222222-2222-2222-2222-222222222222'
-- Usuario Supervisor: '33333333-3333-3333-3333-333333333333'
-- Usuario Trabajador: '44444444-4444-4444-4444-444444444444'

-- ============================================
-- 1. INSPECCIONES (15 registros)
-- ============================================

INSERT INTO inspecciones (codigo, tipo, area, fecha_inspeccion, inspector, hallazgos, nivel_cumplimiento, requiere_accion, accion_correctiva, plazo_accion, checklist, inspector_id, estado) VALUES
('INSP-20250101001', 'Inspección Planeada', 'Producción', '2025-01-15', 'Carlos Méndez', 'Área limpia y ordenada. EPP en uso correcto.', 95, FALSE, NULL, NULL, '{"orden":true,"limpieza":true,"epp_uso":true}', NULL, 'completada'),
('INSP-20250102001', 'Inspección Inopinada', 'Almacén', '2025-01-18', 'Ana Torres', 'Extintores vencidos en pasillo 3. Señalización deficiente.', 65, TRUE, 'Renovar extintores y mejorar señalización', '2025-02-01', '{"orden":true,"equipos_ok":false,"señalizacion":false}', NULL, 'completada'),
('INSP-20250103001', 'Inspección de Equipos', 'Mantenimiento', '2025-01-20', 'Roberto Silva', 'Herramientas en buen estado. Falta mantenimiento preventivo.', 80, TRUE, 'Programar mantenimiento preventivo mensual', '2025-02-15', '{"herramientas_ok":true,"mantenimiento":false}', NULL, 'completada'),
('INSP-20250104001', 'Inspección de EPP', 'Producción', '2025-01-22', 'María López', 'EPP disponible pero algunos cascos con grietas.', 70, TRUE, 'Reemplazar 5 cascos dañados', '2025-01-30', '{"epp_disponible":true,"epp_uso":false}', NULL, 'completada'),
('INSP-20250105001', 'Inspección Planeada', 'Oficina', '2025-01-25', 'Carlos Méndez', 'Ergonomía adecuada. Iluminación correcta.', 90, FALSE, NULL, NULL, '{"orden":true,"limpieza":true}', NULL, 'completada'),
('INSP-20250106001', 'Inspección de Instalaciones', 'Comedor', '2025-01-28', 'Ana Torres', 'Instalaciones limpias. Falta extintor en cocina.', 75, TRUE, 'Instalar extintor clase K en cocina', '2025-02-05', '{"limpieza":true,"equipos_ok":false}', NULL, 'completada'),
('INSP-20250107001', 'Inspección Planeada', 'Producción', '2025-02-01', 'Roberto Silva', 'Maquinaria con guardas de seguridad. Piso resbaladizo.', 85, TRUE, 'Aplicar antideslizante en piso', '2025-02-10', '{"equipos_ok":true,"limpieza":false}', NULL, 'completada'),
('INSP-20250108001', 'Inspección Inopinada', 'Almacén', '2025-02-05', 'María López', 'Estanterías sobrecargadas. Riesgo de colapso.', 50, TRUE, 'Redistribuir carga y reforzar estanterías', '2025-02-08', '{"orden":false,"equipos_ok":false}', NULL, 'completada'),
('INSP-20250109001', 'Inspección de EPP', 'Mantenimiento', '2025-02-08', 'Carlos Méndez', 'Guantes y lentes en buen estado. Faltan botas.', 80, TRUE, 'Adquirir 10 pares de botas de seguridad', '2025-02-20', '{"epp_disponible":false}', NULL, 'completada'),
('INSP-20250110001', 'Inspección Planeada', 'Producción', '2025-02-12', 'Ana Torres', 'Cumplimiento general satisfactorio.', 92, FALSE, NULL, NULL, '{"orden":true,"limpieza":true,"epp_uso":true}', NULL, 'completada'),
('INSP-20250111001', 'Inspección de Equipos', 'Almacén', '2025-02-15', 'Roberto Silva', 'Montacargas sin mantenimiento reciente.', 70, TRUE, 'Mantenimiento preventivo de montacargas', '2025-02-25', '{"equipos_ok":false,"mantenimiento":false}', NULL, 'completada'),
('INSP-20250112001', 'Inspección Planeada', 'Oficina', '2025-02-18', 'María López', 'Salidas de emergencia despejadas. Botiquín completo.', 95, FALSE, NULL, NULL, '{"orden":true,"señalizacion":true}', NULL, 'completada'),
('INSP-20250113001', 'Inspección Inopinada', 'Producción', '2025-02-20', 'Carlos Méndez', 'Trabajadores sin protección auditiva en zona ruidosa.', 60, TRUE, 'Distribuir protectores auditivos y capacitar', '2025-02-28', '{"epp_uso":false}', NULL, 'completada'),
('INSP-20250114001', 'Inspección de Instalaciones', 'Mantenimiento', '2025-02-22', 'Ana Torres', 'Instalaciones eléctricas sin señalización.', 65, TRUE, 'Señalizar tableros eléctricos', '2025-03-05', '{"señalizacion":false}', NULL, 'completada'),
('INSP-20250115001', 'Inspección Planeada', 'Comedor', '2025-02-25', 'Roberto Silva', 'Área limpia y ordenada. Cumple normas sanitarias.', 98, FALSE, NULL, NULL, '{"orden":true,"limpieza":true}', NULL, 'completada');

-- ============================================
-- 2. CAPACITACIONES (10 registros)
-- ============================================

INSERT INTO capacitaciones (codigo, titulo, tema, descripcion, fecha_programada, hora_inicio, hora_fin, instructor, lugar, modalidad, cupo_maximo, obligatoria, materiales, estado, creado_por_id) VALUES
('CAP-20250201001', 'Uso Correcto de EPP', 'Uso de EPP', 'Capacitación sobre el uso adecuado de equipos de protección personal según Ley 29783', '2025-03-05', '09:00', '11:00', 'Ing. Pedro Ramírez', 'Sala de Capacitaciones', 'Presencial', 25, TRUE, 'Manual de EPP, videos demostrativos', 'programada', NULL),
('CAP-20250202001', 'Prevención de Riesgos Laborales', 'Prevención de Riesgos', 'Identificación y prevención de riesgos en el área de trabajo', '2025-03-10', '14:00', '16:00', 'Lic. Carmen Flores', 'Sala de Capacitaciones', 'Presencial', 30, TRUE, 'Presentación PPT, casos prácticos', 'programada', NULL),
('CAP-20250203001', 'Primeros Auxilios Básicos', 'Primeros Auxilios', 'Técnicas básicas de primeros auxilios y RCP', '2025-03-15', '09:00', '12:00', 'Dr. Luis Gonzales', 'Sala de Capacitaciones', 'Presencial', 20, TRUE, 'Botiquín de práctica, maniquí de RCP', 'programada', NULL),
('CAP-20250204001', 'Manejo de Extintores', 'Manejo de Extintores', 'Uso correcto de extintores según tipo de fuego', '2025-03-20', '10:00', '11:30', 'Bombero José Martínez', 'Patio Principal', 'Presencial', 35, TRUE, 'Extintores de práctica', 'programada', NULL),
('CAP-20250205001', 'Trabajo en Altura', 'Trabajo en Altura', 'Procedimientos seguros para trabajo en altura y uso de arnés', '2025-03-25', '08:00', '12:00', 'Ing. Roberto Sánchez', 'Área de Producción', 'Presencial', 15, TRUE, 'Arneses, líneas de vida, manual', 'programada', NULL),
('CAP-20250206001', 'Ergonomía en el Trabajo', 'Ergonomía', 'Posturas correctas y prevención de lesiones musculoesqueléticas', '2025-04-01', '15:00', '17:00', 'Lic. Ana Vargas', 'Sala de Capacitaciones', 'Virtual', 40, FALSE, 'Guía de ergonomía, ejercicios', 'programada', NULL),
('CAP-20250207001', 'Manipulación Manual de Cargas', 'Manipulación Manual de Cargas', 'Técnicas seguras para levantar y transportar cargas', '2025-04-05', '09:00', '11:00', 'Ing. Carlos Ruiz', 'Almacén', 'Presencial', 25, TRUE, 'Manual de técnicas, videos', 'programada', NULL),
('CAP-20250208001', 'Seguridad Eléctrica', 'Seguridad Eléctrica', 'Prevención de riesgos eléctricos y procedimientos de bloqueo', '2025-04-10', '13:00', '16:00', 'Ing. Miguel Torres', 'Sala de Capacitaciones', 'Presencial', 20, TRUE, 'Manual de seguridad eléctrica', 'programada', NULL),
('CAP-20250209001', 'Espacios Confinados', 'Espacios Confinados', 'Procedimientos de entrada y trabajo seguro en espacios confinados', '2025-04-15', '08:00', '13:00', 'Ing. Patricia Díaz', 'Área de Mantenimiento', 'Presencial', 12, TRUE, 'Equipos de medición, manual', 'programada', NULL),
('CAP-20250210001', 'Comité de SST', 'Prevención de Riesgos', 'Funciones y responsabilidades del Comité de SST según Ley 29783', '2025-04-20', '10:00', '12:00', 'Abog. Sandra Morales', 'Sala de Capacitaciones', 'Híbrida', 30, TRUE, 'Ley 29783, reglamento interno', 'programada', NULL);

-- ============================================
-- 3. EPP - EQUIPOS DE PROTECCIÓN PERSONAL (15 registros)
-- ============================================

INSERT INTO epp (codigo, nombre, tipo, marca, modelo, area, cantidad, fecha_adquisicion, fecha_vencimiento, responsable_id, observaciones, estado) VALUES
('EPP-20250101', 'Cascos de Seguridad Blancos', 'Casco', 'MSA', 'V-Gard', 'Producción', 50, '2024-01-15', '2026-01-15', NULL, 'Para personal de producción', 'activo'),
('EPP-20250102', 'Guantes de Nitrilo', 'Guantes', 'Ansell', 'TouchNTuff', 'Producción', 100, '2024-06-10', '2025-06-10', NULL, 'Resistentes a químicos', 'activo'),
('EPP-20250103', 'Lentes de Seguridad', 'Lentes', '3M', 'SecureFit', 'Producción', 75, '2024-03-20', '2026-03-20', NULL, 'Antiempañantes', 'activo'),
('EPP-20250104', 'Botas de Seguridad', 'Botas', 'Caterpillar', 'Holton', 'Producción', 60, '2024-02-01', '2026-02-01', NULL, 'Punta de acero', 'activo'),
('EPP-20250105', 'Arnés de Seguridad', 'Arnés', 'Miller', 'Titan', 'Mantenimiento', 15, '2024-05-15', '2026-05-15', NULL, 'Para trabajo en altura', 'activo'),
('EPP-20250106', 'Respiradores N95', 'Respirador', '3M', 'Aura 9210', 'Producción', 200, '2024-08-01', '2025-08-01', NULL, 'Protección respiratoria', 'activo'),
('EPP-20250107', 'Protectores Auditivos', 'Protector Auditivo', 'Howard Leight', 'Impact Sport', 'Producción', 80, '2024-04-10', '2026-04-10', NULL, 'Reducción de ruido 25dB', 'activo'),
('EPP-20250108', 'Chalecos Reflectivos', 'Chaleco', 'Truper', 'Alta Visibilidad', 'Almacén', 40, '2024-07-05', '2026-07-05', NULL, 'Color naranja', 'activo'),
('EPP-20250109', 'Mascarillas Quirúrgicas', 'Mascarilla', 'Medicom', 'SafeMask', 'Oficina', 500, '2024-09-01', '2025-09-01', NULL, 'Uso general', 'activo'),
('EPP-20250110', 'Guantes de Cuero', 'Guantes', 'Wells Lamont', 'Premium', 'Mantenimiento', 50, '2024-01-20', '2025-12-20', NULL, 'Para trabajos pesados', 'activo'),
('EPP-20250111', 'Cascos Amarillos Visitantes', 'Casco', 'MSA', 'V-Gard', 'General', 20, '2024-03-01', '2026-03-01', NULL, 'Para visitantes', 'activo'),
('EPP-20250112', 'Lentes Oscuros para Soldadura', 'Lentes', 'Lincoln', 'Shade 10', 'Mantenimiento', 10, '2024-06-15', '2026-06-15', NULL, 'Protección UV', 'activo'),
('EPP-20250113', 'Guantes Dieléctricos', 'Guantes', 'Salisbury', 'Class 0', 'Mantenimiento', 8, '2024-10-01', '2025-10-01', NULL, 'Trabajo eléctrico', 'activo'),
('EPP-20250114', 'Botas de Jebe', 'Botas', 'Bata', 'Industriales', 'Almacén', 30, '2024-05-20', '2026-05-20', NULL, 'Impermeables', 'activo'),
('EPP-20250115', 'Respiradores Reutilizables', 'Respirador', '3M', '6200', 'Producción', 25, '2024-11-01', '2026-11-01', NULL, 'Con filtros intercambiables', 'activo');

-- ============================================
-- 4. DOCUMENTOS (10 registros)
-- ============================================

INSERT INTO documentos (codigo, nombre, categoria, version, descripcion, fecha_subida, fecha_vigencia, requiere_revision, frecuencia_revision, tags, formato, tamaño_kb, estado, subido_por_id, url_archivo) VALUES
('DOC-20250101', 'Política de Seguridad y Salud en el Trabajo', 'Políticas SST', '2.0', 'Política general de SST de la empresa según Ley 29783', '2025-01-10 10:00:00', '2026-01-10', TRUE, 'Anual', 'política, sst, ley29783', 'PDF', 245, 'vigente', NULL, '/storage/documentos/politica_sst_v2.pdf'),
('DOC-20250102', 'Procedimiento de Trabajo en Altura', 'Procedimientos', '1.5', 'Procedimiento detallado para trabajos en altura', '2025-01-15 14:30:00', '2025-12-31', TRUE, 'Semestral', 'procedimiento, altura, seguridad', 'PDF', 180, 'vigente', NULL, '/storage/documentos/proc_altura_v1.5.pdf'),
('DOC-20250103', 'Instructivo de Uso de Extintores', 'Instructivos', '1.0', 'Guía paso a paso para uso de extintores', '2025-01-20 09:00:00', '2026-01-20', FALSE, NULL, 'instructivo, extintor, emergencia', 'PDF', 95, 'vigente', NULL, '/storage/documentos/inst_extintores.pdf'),
('DOC-20250104', 'Registro de Inspecciones 2024', 'Registros', '1.0', 'Compilado de inspecciones realizadas en 2024', '2025-01-05 16:00:00', NULL, FALSE, NULL, 'registro, inspecciones, 2024', 'XLSX', 420, 'vigente', NULL, '/storage/documentos/reg_inspecciones_2024.xlsx'),
('DOC-20250105', 'Certificado ISO 45001', 'Certificados', '1.0', 'Certificación ISO 45001:2018 de la empresa', '2024-12-01 10:00:00', '2027-12-01', FALSE, NULL, 'certificado, iso45001, calidad', 'PDF', 1250, 'vigente', NULL, '/storage/documentos/cert_iso45001.pdf'),
('DOC-20250106', 'Ley 29783 - Ley de SST', 'Normativa Legal', '1.0', 'Texto completo de la Ley 29783 y modificatorias', '2025-01-08 11:00:00', NULL, FALSE, NULL, 'ley, normativa, legal', 'PDF', 580, 'vigente', NULL, '/storage/documentos/ley_29783.pdf'),
('DOC-20250107', 'IPERC Área de Producción', 'IPERC', '3.0', 'Identificación de Peligros y Evaluación de Riesgos - Producción', '2025-02-01 08:00:00', '2025-08-01', TRUE, 'Semestral', 'iperc, producción, riesgos', 'XLSX', 350, 'vigente', NULL, '/storage/documentos/iperc_produccion_v3.xlsx'),
('DOC-20250108', 'Plan de Emergencia y Evacuación', 'Planes de Emergencia', '2.0', 'Plan de respuesta ante emergencias y evacuación', '2025-01-25 13:00:00', '2026-01-25', TRUE, 'Anual', 'emergencia, evacuación, plan', 'PDF', 890, 'vigente', NULL, '/storage/documentos/plan_emergencia_v2.pdf'),
('DOC-20250109', 'Informe de Auditoría Interna SST 2024', 'Auditorías', '1.0', 'Resultados de auditoría interna de SST del año 2024', '2025-01-30 15:00:00', NULL, FALSE, NULL, 'auditoría, informe, 2024', 'PDF', 675, 'vigente', NULL, '/storage/documentos/auditoria_sst_2024.pdf'),
('DOC-20250110', 'Manual de Primeros Auxilios', 'Instructivos', '1.0', 'Manual ilustrado de primeros auxilios básicos', '2025-02-05 10:00:00', '2027-02-05', FALSE, NULL, 'manual, primeros auxilios, salud', 'PDF', 1120, 'vigente', NULL, '/storage/documentos/manual_primeros_auxilios.pdf');

-- ============================================
-- RESUMEN DE DATOS INSERTADOS
-- ============================================
-- Inspecciones: 15 registros
-- Capacitaciones: 10 registros
-- EPP: 15 registros
-- Documentos: 10 registros
-- TOTAL: 50 registros

-- ============================================
-- VERIFICACIÓN
-- ============================================
-- Ejecuta estas consultas para verificar los datos insertados:

SELECT 'Inspecciones' as tabla, COUNT(*) as total FROM inspecciones
UNION ALL
SELECT 'Capacitaciones', COUNT(*) FROM capacitaciones
UNION ALL
SELECT 'EPP', COUNT(*) FROM epp
UNION ALL
SELECT 'Documentos', COUNT(*) FROM documentos;

-- ============================================
-- FIN DEL SCRIPT
-- ============================================
