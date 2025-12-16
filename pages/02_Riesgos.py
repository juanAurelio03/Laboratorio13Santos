import streamlit as st
import pandas as pd
from datetime import datetime
from utils.db import init_supabase, get_riesgos, crear_riesgo
from utils.n8n import disparar_webhook_riesgo
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

col1, col2 = st.columns([3, 1])

with col1:
    st.subheader("Gestión de Riesgos - Matriz de Evaluación")

with col2:
    if st.button("➕ Crear Riesgo"):
        st.session_state.mostrar_formulario = not st.session_state.get('mostrar_formulario', False)

# Formulario para crear riesgo
if st.session_state.get('mostrar_formulario', False):
    st.warning("📝 Formulario: Registrar Nuevo Riesgo")
    
    col1, col2 = st.columns(2)
    
    with col1:
        descripcion = st.text_area("Descripción del Riesgo", height=80)
        area = st.selectbox("Área", ["Producción", "Almacén", "Oficina", "Mantenimiento"])
        probabilidad = st.slider("Probabilidad (1-5)", 1, 5, 3)
    
    with col2:
        puesto = st.text_input("Puesto de Trabajo")
        severidad = st.slider("Severidad (1-5)", 1, 5, 3)
        acciones = st.text_area("Acciones de Mitigación", height=80)
    
    nivel_riesgo = probabilidad * severidad
    nivel_texto = "🟢 Bajo" if nivel_riesgo <= 6 else "🟡 Medio" if nivel_riesgo <= 12 else "🔴 Alto"
    
    st.info(f"**Nivel de Riesgo:** {nivel_texto} (Puntuación: {nivel_riesgo})")
    
    if st.button("💾 Guardar Riesgo", type="primary"):
        datos = {
            'codigo': f"RG-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'descripcion': descripcion,
            'area': area,
            'puesto_trabajo': puesto,
            'probabilidad': probabilidad,
            'severidad': severidad,
            'nivel_riesgo': f"{nivel_texto}",
            'acciones_mitigacion': acciones,
            'estado': 'pendiente',
            'responsable_id': user['id']
        }
        
        try:
            crear_riesgo(db, datos)
            disparar_webhook_riesgo(datos)
            st.success("✅ Riesgo creado exitosamente")
            st.session_state.mostrar_formulario = False
            st.rerun()
        except Exception as e:
            st.error(f"Error: {str(e)}")

st.divider()

# Tabla de riesgos
st.subheader("📋 Riesgos Registrados")

riesgos = get_riesgos(db)

if riesgos:
    df = pd.DataFrame(riesgos)
    df_display = df[['codigo', 'descripcion', 'area', 'probabilidad', 'severidad', 'nivel_riesgo', 'estado']].copy()
    
    st.dataframe(df_display, use_container_width=True, hide_index=True)
    
    st.caption(f"Total: {len(riesgos)} riesgos registrados")
else:
    st.info("No hay riesgos registrados aún")
