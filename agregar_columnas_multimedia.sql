-- ============================================
-- AGREGAR COLUMNAS PARA FOTOS Y VIDEOS EN INCIDENTES
-- ============================================

-- Agregar columna para foto (Base64)
ALTER TABLE incidentes 
ADD COLUMN IF NOT EXISTS foto_url TEXT;

-- Agregar columna para video (Base64)
ALTER TABLE incidentes 
ADD COLUMN IF NOT EXISTS video_url TEXT;

-- Comentarios
COMMENT ON COLUMN incidentes.foto_url IS 'Foto del incidente en formato Base64 (data:image/jpeg;base64,...)';
COMMENT ON COLUMN incidentes.video_url IS 'Video del incidente en formato Base64 (data:video/mp4;base64,...)';

-- Verificar que las columnas se agregaron
SELECT column_name, data_type 
FROM information_schema.columns 
WHERE table_name = 'incidentes' 
AND column_name IN ('foto_url', 'video_url');

-- ============================================
-- FIN DEL SCRIPT
-- ============================================
