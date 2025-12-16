# 🎨 Guía Visual del Sistema SST

## 📸 Capturas de Pantalla Esperadas

### 1. Pantalla de Login

```
┌─────────────────────────────────────────────────────┐
│                                                     │
│         🛡️ Sistema Integral de SST - Perú          │
│    Gestión de Seguridad y Salud en el Trabajo      │
│                   - Ley 29783 -                     │
│                                                     │
│  ─────────────────────────────────────────────────  │
│                                                     │
│              Iniciar Sesión                         │
│                                                     │
│  Email:                                             │
│  ┌─────────────────────────────────────────┐       │
│  │ tu@email.com                            │       │
│  └─────────────────────────────────────────┘       │
│                                                     │
│  Contraseña:                                        │
│  ┌─────────────────────────────────────────┐       │
│  │ ••••••••                                │       │
│  └─────────────────────────────────────────┘       │
│                                                     │
│  ┌─────────────────────────────────────────┐       │
│  │           INGRESAR                      │       │
│  └─────────────────────────────────────────┘       │
│                                                     │
│  ─────────────────────────────────────────────────  │
│  📝 Datos de prueba:                                │
│  📧 admin@sst.com / 🔑 password123                  │
│  📧 supervisor@sst.com / 🔑 password123             │
│                                                     │
└─────────────────────────────────────────────────────┘
```

### 2. Dashboard Principal

```
┌─────────────────────────────────────────────────────┐
│ Sidebar:                                            │
│ ┌─────────────────┐                                 │
│ │ 🛡️ Sistema SST  │  Dashboard Principal            │
│ │                 │                                 │
│ │ Usuario: Admin  │  ┌──────┐ ┌──────┐ ┌──────┐   │
│ │ Rol: Admin      │  │ 12   │ │  3   │ │  7   │   │
│ │ Área: Admin     │  │Riesgos│ │Incid.│ │Accion│   │
│ │                 │  │Activos│ │Abiert│ │Pend. │   │
│ │ ───────────────  │  │ -2 ▼ │ │ +1 ▲ │ │  0   │   │
│ │                 │  └──────┘ └──────┘ └──────┘   │
│ │ Navegación:     │                                 │
│ │ ● 📊 Dashboard  │  ────────────────────────────   │
│ │ ○ ⚠️ Riesgos    │                                 │
│ │ ○ 🚨 Incidentes │  Riesgos por Área               │
│ │ ○ 👤 Mi Perfil  │  ┌─────────────────────────┐   │
│ │                 │  │   [Gráfico de Pastel]   │   │
│ │ ───────────────  │  │   Producción: 40%       │   │
│ │                 │  │   Almacén: 30%          │   │
│ │ 🚪 Cerrar Sesión│  │   Oficina: 20%          │   │
│ └─────────────────┘  │   Mantenimiento: 10%    │   │
│                      └─────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

### 3. Módulo de Riesgos

```
┌─────────────────────────────────────────────────────┐
│  Gestión de Riesgos - Matriz de Evaluación          │
│                                    [➕ Crear Riesgo] │
│                                                     │
│  📝 Formulario: Registrar Nuevo Riesgo              │
│                                                     │
│  Descripción del Riesgo:        Puesto de Trabajo: │
│  ┌────────────────────────┐     ┌────────────────┐ │
│  │ Caída desde altura...  │     │ Almacenero     │ │
│  │                        │     └────────────────┘ │
│  └────────────────────────┘                        │
│                                                     │
│  Área:                          Severidad (1-5):   │
│  ┌────────────────────────┐     ┌────────────────┐ │
│  │ Almacén ▼              │     │ ●●●●○ 4        │ │
│  └────────────────────────┘     └────────────────┘ │
│                                                     │
│  Probabilidad (1-5):            Acciones:          │
│  ┌────────────────────────┐     ┌────────────────┐ │
│  │ ●●●●○ 4                │     │ Instalar redes │ │
│  └────────────────────────┘     └────────────────┘ │
│                                                     │
│  ℹ️ Nivel de Riesgo: 🔴 Alto (Puntuación: 16)      │
│                                                     │
│  ┌─────────────────────────────────────────┐       │
│  │         💾 GUARDAR RIESGO               │       │
│  └─────────────────────────────────────────┘       │
│                                                     │
│  ─────────────────────────────────────────────────  │
│                                                     │
│  📋 Riesgos Registrados                             │
│  ┌─────────────────────────────────────────────┐   │
│  │Código│Descripción│Área│P│S│Nivel│Estado   │   │
│  ├─────────────────────────────────────────────┤   │
│  │RG-001│Caída...   │Alm.│4│4│🔴Alto│Pendiente│   │
│  │RG-002│Ruido...   │Prod│5│3│🔴Alto│Proceso  │   │
│  │RG-003│Postura... │Ofic│3│2│🟢Bajo│Completo │   │
│  └─────────────────────────────────────────────┘   │
│  Total: 12 riesgos registrados                      │
└─────────────────────────────────────────────────────┘
```

### 4. Módulo de Incidentes

```
┌─────────────────────────────────────────────────────┐
│  🚨 Reportar Incidente/Accidente                    │
│  Completa este formulario en caso de cualquier      │
│  incidente o accidente en tu área de trabajo        │
│                                                     │
│  Título del Incidente:      Descripción detallada: │
│  ┌────────────────────┐     ┌────────────────────┐ │
│  │ Corte en mano...   │     │ Trabajador sufrió  │ │
│  └────────────────────┘     │ corte al manipular │ │
│                             │ herramienta sin... │ │
│  Tipo:                      └────────────────────┘ │
│  ┌────────────────────┐                            │
│  │ Accidente ▼        │     Número de lesionados:  │
│  └────────────────────┘     ┌────────────────────┐ │
│                             │ 1                  │ │
│  Área donde ocurrió:        └────────────────────┘ │
│  ┌────────────────────┐                            │
│  │ Producción ▼       │     📷 Foto del Incidente: │
│  └────────────────────┘     [Subir archivo...]     │
│                                                     │
│  Fecha del Incidente:       🎥 Video (opcional):   │
│  ┌────────────────────┐     [Subir archivo...]     │
│  │ 2025-01-25         │                            │
│  └────────────────────┘                            │
│                                                     │
│  Gravedad:                                          │
│  ┌────────────────────┐                            │
│  │ Leve ▼             │                            │
│  └────────────────────┘                            │
│                                                     │
│  ┌─────────────────────────────────────────┐       │
│  │       📤 REPORTAR INCIDENTE             │       │
│  └─────────────────────────────────────────┘       │
│                                                     │
│  ─────────────────────────────────────────────────  │
│                                                     │
│  📋 Historial de Incidentes                         │
│  ┌─────────────────────────────────────────────┐   │
│  │Código│Título│Área│Tipo│Gravedad│Estado│Fecha│   │
│  ├─────────────────────────────────────────────┤   │
│  │INC-01│Corte │Prod│Acc.│Leve    │Cerr. │...│   │
│  │INC-02│Derram│Prod│Inc.│Moderada│Cerr. │...│   │
│  │INC-03│Caída │Alm.│Cuasi│Moderada│Invest│...│   │
│  └─────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────┘
```

## 🎨 Paleta de Colores

- **Fondo principal**: `#f5f5f5` (gris claro)
- **Sidebar**: `#1e3a5f` (azul oscuro)
- **Títulos**: `#1e3a5f` (azul oscuro)
- **Botones primarios**: Azul Streamlit
- **Riesgo Alto**: 🔴 Rojo
- **Riesgo Medio**: 🟡 Amarillo
- **Riesgo Bajo**: 🟢 Verde

## 📱 Características de UI/UX

### ✅ Implementadas
- Diseño responsive (se adapta a diferentes tamaños)
- Iconos emoji para mejor visualización
- Métricas con deltas (▲ ▼)
- Formularios en columnas (mejor uso del espacio)
- Tablas con `use_container_width=True`
- Dividers para separar secciones
- Mensajes de éxito/error con colores
- Balloons al reportar incidente 🎈

### 🎯 Elementos Interactivos
- Botones con `type="primary"` para acciones principales
- Sliders para probabilidad y severidad
- Selectboxes para opciones predefinidas
- File uploaders para fotos y videos
- Date input para fechas
- Text areas para descripciones largas

## 🚀 Flujo de Usuario

### Usuario Admin/Supervisor:
1. Login → Dashboard
2. Ver métricas y gráficos
3. Ir a Riesgos → Crear nuevo riesgo
4. Ir a Incidentes → Ver historial
5. Mi Perfil → Ver información
6. Cerrar Sesión

### Usuario Trabajador:
1. Login → Menú simplificado
2. Reportar Incidente → Llenar formulario
3. Ver confirmación
4. Mi Perfil
5. Cerrar Sesión

## 📊 Gráficos (Plotly)

### Dashboard:
1. **Pie Chart**: Distribución de riesgos por área
   - Interactivo (hover para ver detalles)
   - Colores automáticos

2. **Bar Chart**: Incidentes por gravedad
   - Eje X: Gravedad
   - Eje Y: Cantidad
   - Colores por categoría

## 🔔 Notificaciones

### Mensajes de Éxito:
- ✅ "Riesgo creado exitosamente"
- ✅ "Incidente reportado exitosamente"
- 📌 "Código de Incidente: INC-..."

### Mensajes de Error:
- ❌ "Contraseña incorrecta"
- ❌ "Usuario no encontrado"
- ⚠️ "Completa todos los campos"

### Mensajes Informativos:
- ℹ️ "Nivel de Riesgo: 🔴 Alto (Puntuación: 16)"
- 📝 "Datos de prueba: admin@sst.com / password123"

---

**Nota**: Esta es una representación visual en texto. La aplicación real
tendrá los colores, estilos y componentes de Streamlit con mejor apariencia.
