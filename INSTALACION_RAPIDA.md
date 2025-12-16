# 🚀 Guía de Instalación Rápida - Sistema SST

## ⚡ Inicio Rápido (5 minutos)

### 1️⃣ Instalar Dependencia Nueva

```bash
pip install reportlab==4.0.7
```

### 2️⃣ Crear Tablas en Supabase

1. Ve a tu proyecto en Supabase → SQL Editor
2. Abre el archivo `crear_tablas.sql`
3. Copia todo el contenido y ejecútalo
4. Verifica que se crearon 5 tablas nuevas:
   - `inspecciones`
   - `capacitaciones`
   - `capacitacion_asistentes`
   - `epp`
   - `documentos`

### 3️⃣ Ejecutar la Aplicación

```bash
streamlit run app.py
```

### 4️⃣ Explorar las Nuevas Funcionalidades

Inicia sesión y verás el nuevo menú con:
- 🔍 Inspecciones
- 📚 Capacitaciones
- 🦺 EPP
- 📁 Documental
- 📊 Reportes (con generación de PDF)

---

## 📋 Nuevas Funcionalidades

### 1. Inspecciones de Seguridad
- Registrar inspecciones con checklist
- Historial con filtros
- Estadísticas de cumplimiento

### 2. Capacitaciones
- Programar capacitaciones
- Inscripción de usuarios
- Control de asistencia
- Gestión de cupos

### 3. Gestión de EPP
- Inventario completo
- Alertas de vencimiento
- Renovación automática
- Reportes por tipo

### 4. Gestión Documental
- Repositorio de documentos
- Control de versiones
- Búsqueda avanzada
- Gestión de vigencia

### 5. Reportes con PDF
- **Reporte de Incidentes** (PDF descargable)
- **Matriz de Riesgos** (PDF descargable)
- Filtros personalizables
- Generación instantánea

---

## 🔄 Workflows n8n (Opcional)

Si quieres usar las automatizaciones:

### Opción A: Instalar n8n Local

```bash
npm install -g n8n
n8n start
```

### Opción B: Usar Simulador (Sin instalar n8n)

```bash
pip install Flask==3.0.0
python simulador_n8n.py
```

Luego actualiza tu `.env`:
```
N8N_WEBHOOK_INCIDENTE=http://localhost:5678/webhook/reportar-incidente
N8N_WEBHOOK_RIESGO=http://localhost:5678/webhook/crear-riesgo
```

### Importar Workflows

1. Abre n8n en http://localhost:5678
2. Importa los 3 archivos JSON de `n8n_workflows/`:
   - `incidente_registrado.json`
   - `alerta_epp_vencimiento.json`
   - `recordatorio_capacitacion.json`
3. Activa cada workflow (switch verde)

---

## ✅ Verificación

### Checklist de Instalación:

- [ ] `reportlab` instalado
- [ ] Tablas creadas en Supabase
- [ ] Streamlit corriendo sin errores
- [ ] Puedes acceder a las nuevas páginas
- [ ] Puedes generar PDFs en Reportes

### Checklist n8n (Opcional):

- [ ] n8n instalado o simulador corriendo
- [ ] Workflows importados
- [ ] Workflows activados
- [ ] URLs actualizadas en `.env`

---

## 🎯 Prueba Rápida

1. **Inspecciones**: Registra una inspección de prueba
2. **Capacitaciones**: Programa una capacitación
3. **EPP**: Registra un EPP con fecha de vencimiento próxima
4. **Reportes**: Genera un PDF de incidentes

---

## 📚 Documentación Completa

- `RESUMEN_CAMBIOS.md` - Lista completa de cambios
- `GUIA_N8N.md` - Guía detallada de n8n
- `crear_tablas.sql` - Script SQL completo

---

## ❓ Problemas Comunes

### Error: "No module named 'reportlab'"
```bash
pip install reportlab==4.0.7
```

### Error: "relation 'inspecciones' does not exist"
- Ejecuta el script `crear_tablas.sql` en Supabase

### Las nuevas páginas no aparecen
- Reinicia Streamlit (Ctrl+C y `streamlit run app.py`)

---

## 🎉 ¡Listo!

Tu sistema SST ahora incluye:
- ✅ 8 módulos completos
- ✅ Generación de PDFs
- ✅ 3 workflows de automatización
- ✅ Gestión integral según Ley 29783

**¡Disfruta tu sistema mejorado!** 🛡️
