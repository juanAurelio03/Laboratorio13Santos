# 🔄 Diagrama de Flujo: Streamlit ↔ n8n

## Flujo Completo de un Incidente

```mermaid
sequenceDiagram
    participant U as Usuario
    participant S as Streamlit
    participant DB as Supabase
    participant N as n8n
    participant SL as Slack
    participant E as Email
    
    U->>S: 1. Reporta Incidente
    S->>DB: 2. Guarda en BD
    DB-->>S: 3. Confirmación
    S->>N: 4. POST /webhook/reportar-incidente
    
    Note over N: Evalúa gravedad
    
    alt Incidente Grave
        N->>SL: 5a. Notificación Urgente
        N->>E: 6a. Email a Gerencia
        N->>N: 7a. Crea Tarea Urgente
    else Incidente Normal
        N->>SL: 5b. Notificación Normal
        N->>E: 6b. Email a SST
    end
    
    N-->>S: 8. Response (200 OK)
    S-->>U: 9. "Incidente reportado ✅"
```

## Arquitectura Simplificada

```
┌─────────────────────────────────────────────────────────────┐
│                    USUARIO (Navegador)                       │
└───────────────────────────┬─────────────────────────────────┘
                            │
                            ↓
┌─────────────────────────────────────────────────────────────┐
│                  STREAMLIT (Puerto 8501)                     │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐      │
│  │   Login      │  │   Riesgos    │  │  Incidentes  │      │
│  └──────────────┘  └──────────────┘  └──────────────┘      │
└────────┬──────────────────────────────────────┬─────────────┘
         │                                       │
         ↓                                       ↓
┌─────────────────────┐              ┌─────────────────────┐
│   SUPABASE (Cloud)  │              │   n8n (Puerto 5678) │
│  ┌───────────────┐  │              │  ┌───────────────┐  │
│  │   usuarios    │  │              │  │   Workflow    │  │
│  │   riesgos     │  │              │  │   Incidentes  │  │
│  │   incidentes  │  │              │  └───────┬───────┘  │
│  └───────────────┘  │              │          │          │
└─────────────────────┘              └──────────┼──────────┘
                                                 │
                        ┌────────────────────────┼────────────────────┐
                        ↓                        ↓                    ↓
              ┌──────────────┐        ┌──────────────┐    ┌──────────────┐
              │    Slack     │        │    Email     │    │   Todoist    │
              │ Notificaciones│        │   (SMTP)     │    │   (Tareas)   │
              └──────────────┘        └──────────────┘    └──────────────┘
```

## Flujo de Datos: Crear Riesgo

```
1. Usuario completa formulario
   ↓
2. Streamlit valida datos
   ↓
3. Calcula nivel de riesgo (Probabilidad × Severidad)
   ↓
4. Guarda en Supabase
   ↓
5. Envía a n8n webhook
   ↓
6. n8n evalúa: ¿Nivel Alto?
   ├─ SÍ → Alerta Gerencia + Tarea 7 días
   └─ NO → Notificación SST
   ↓
7. Usuario ve confirmación
```

## Ejemplo de Datos Enviados a n8n

### Cuando se reporta un incidente:

```json
{
  "codigo": "INC-20250125093045",
  "titulo": "Caída en escalera",
  "descripcion": "Trabajador resbaló en escalera mojada",
  "tipo": "Accidente",
  "area": "Producción",
  "fecha_ocurrencia": "2025-01-25T09:30:00",
  "gravedad": "Grave",
  "lesionados": 1,
  "reportado_por_id": 3,
  "estado": "abierto"
}
```

### n8n procesa y decide:

```javascript
// En el nodo "¿Es Grave?"
if (gravedad === "Grave" || gravedad === "Muy Grave") {
  // Ruta 1: Notificación urgente
  enviarSlack("🚨 INCIDENTE GRAVE");
  enviarEmail("gerencia@empresa.com");
  crearTarea("Urgente", "hoy");
} else {
  // Ruta 2: Notificación normal
  enviarSlack("⚠️ Nuevo incidente");
  enviarEmail("sst@empresa.com");
}
```

## Estados del Sistema

```
┌─────────────────┐
│ n8n APAGADO     │ → Streamlit funciona, pero NO hay notificaciones
└─────────────────┘

┌─────────────────┐
│ n8n ENCENDIDO   │ → Streamlit + Notificaciones automáticas
│ pero INACTIVO   │    (workflows con switch rojo)
└─────────────────┘

┌─────────────────┐
│ n8n ENCENDIDO   │ → ✅ Sistema completo funcionando
│ y ACTIVO        │    (workflows con switch verde)
└─────────────────┘
```

## Ventajas de usar n8n

✅ **Sin código:** Configuras notificaciones sin programar
✅ **Visual:** Ves el flujo de datos en tiempo real
✅ **Flexible:** Puedes agregar más servicios (Discord, Teams, etc.)
✅ **Logs:** Historial de todas las ejecuciones
✅ **Condicional:** Diferentes acciones según la gravedad
✅ **Escalable:** Puedes crear workflows más complejos

## Alternativas a n8n

Si no quieres usar n8n, podrías:

1. **Enviar emails directamente desde Python:**
   ```python
   import smtplib
   # Código para enviar email
   ```

2. **Usar Zapier/Make.com** (similar a n8n pero en la nube)

3. **Usar servicios de notificación:**
   - Twilio (SMS)
   - SendGrid (Email)
   - Slack API directamente

**Pero n8n es mejor porque:**
- Es gratis y open source
- Puedes modificar los flujos sin tocar código
- Tiene interfaz visual
- Soporta cientos de integraciones
