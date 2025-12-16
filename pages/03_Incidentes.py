import streamlit as st
import pandas as pd
from datetime import datetime
import base64
from utils.db import init_supabase, get_incidentes, crear_incidente
from utils.n8n import disparar_webhook_incidente
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

st.subheader("🚨 Reportar Incidente/Accidente")
st.write("Completa este formulario en caso de cualquier incidente o accidente en tu área de trabajo")

col1, col2 = st.columns(2)

with col1:
    titulo = st.text_input("Título del Incidente")
    tipo = st.selectbox("Tipo", ["Accidente", "Incidente", "Cuasi-accidente"])
    area = st.selectbox("Área donde ocurrió", ["Producción", "Almacén", "Oficina", "Mantenimiento"])
    fecha_ocurrencia = st.date_input("Fecha del Incidente")
    gravedad = st.selectbox("Gravedad", ["Leve", "Moderada", "Grave", "Muy Grave"])

with col2:
    descripcion = st.text_area("Descripción detallada", height=100)
    lesionados = st.number_input("Número de lesionados", min_value=0, max_value=100)
    foto = st.file_uploader("📷 Foto del Incidente", type=['jpg', 'jpeg', 'png'])
    video = st.file_uploader("🎥 Video (opcional)", type=['mp4', 'mov', 'avi'])

if st.button("📤 Reportar Incidente", type="primary", use_container_width=True):
    if not titulo or not descripcion:
        st.error("⚠️ Completa los campos obligatorios")
    else:
        # Procesar foto
        foto_base64 = None
        if foto:
            try:
                foto_bytes = foto.read()
                foto_base64 = base64.b64encode(foto_bytes).decode('utf-8')
                foto_tipo = foto.type
            except Exception as e:
                st.warning(f"No se pudo procesar la foto: {str(e)}")
        
        # Procesar video
        video_base64 = None
        if video:
            try:
                video_bytes = video.read()
                # Solo guardar videos pequeños (< 5MB)
                if len(video_bytes) > 5 * 1024 * 1024:
                    st.warning("⚠️ El video es muy grande (máx 5MB). No se guardará.")
                else:
                    video_base64 = base64.b64encode(video_bytes).decode('utf-8')
                    video_tipo = video.type
            except Exception as e:
                st.warning(f"No se pudo procesar el video: {str(e)}")
        
        datos = {
            'codigo': f"INC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
            'titulo': titulo,
            'descripcion': descripcion,
            'tipo': tipo,
            'area': area,
            'fecha_ocurrencia': datetime.combine(fecha_ocurrencia, datetime.min.time()).isoformat(),
            'gravedad': gravedad,
            'lesionados': lesionados,
            'reportado_por_id': user['id'],
            'estado': 'abierto',
            'foto_url': f"data:{foto_tipo};base64,{foto_base64}" if foto_base64 else None,
            'video_url': f"data:{video_tipo};base64,{video_base64}" if video_base64 else None
        }
        
        try:
            crear_incidente(db, datos)
            disparar_webhook_incidente(datos)
            st.success("✅ Incidente reportado exitosamente")
            st.info(f"📌 Código de Incidente: {datos['codigo']}")
            if foto:
                st.success("📷 Foto guardada correctamente")
            if video and video_base64:
                st.success("🎥 Video guardado correctamente")
            st.balloons()
        except Exception as e:
            st.error(f"Error: {str(e)}")

st.divider()

# Tabla de incidentes
st.subheader("📋 Historial de Incidentes")

incidentes = get_incidentes(db)

if incidentes:
    df = pd.DataFrame(incidentes)
    
    # Mostrar tabla resumida
    df_display = df[['codigo', 'titulo', 'area', 'tipo', 'gravedad', 'estado', 'fecha_ocurrencia']].copy()
    st.dataframe(df_display, use_container_width=True, hide_index=True)
    
    # Mostrar detalles con imágenes
    st.divider()
    st.subheader("🔍 Ver Detalles con Evidencias")
    
    # Selector de incidente
    incidente_seleccionado = st.selectbox(
        "Selecciona un incidente para ver detalles:",
        options=df['codigo'].tolist(),
        format_func=lambda x: f"{x} - {df[df['codigo']==x]['titulo'].values[0]}"
    )
    
    if incidente_seleccionado:
        inc = df[df['codigo'] == incidente_seleccionado].iloc[0]
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.write(f"**Código:** {inc['codigo']}")
            st.write(f"**Título:** {inc['titulo']}")
            st.write(f"**Descripción:** {inc['descripcion']}")
            st.write(f"**Tipo:** {inc['tipo']}")
            st.write(f"**Área:** {inc['area']}")
            st.write(f"**Gravedad:** {inc['gravedad']}")
            st.write(f"**Fecha:** {inc['fecha_ocurrencia']}")
            st.write(f"**Lesionados:** {inc['lesionados']}")
            st.write(f"**Estado:** {inc['estado']}")
        
        with col2:
            # Mostrar foto si existe
            if inc.get('foto_url') and inc['foto_url']:
                st.write("**📷 Evidencia Fotográfica:**")
                try:
                    st.image(inc['foto_url'], caption="Foto del incidente", use_container_width=True)
                except Exception as e:
                    st.error(f"Error al mostrar foto: {str(e)}")
            
            # Mostrar video si existe
            if inc.get('video_url') and inc['video_url']:
                st.write("**🎥 Video:**")
                try:
                    st.video(inc['video_url'])
                except Exception as e:
                    st.error(f"Error al mostrar video: {str(e)}")
else:
    st.info("No hay incidentes registrados")
