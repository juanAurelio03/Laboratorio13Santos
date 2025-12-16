import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from utils.db import init_supabase
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

st.title("📚 Capacitaciones SST")

tab1, tab2, tab3 = st.tabs(["📅 Programar Capacitación", "👥 Mis Capacitaciones", "📊 Gestión"])

with tab1:
    st.subheader("Programar Nueva Capacitación")
    
    if user['rol'] not in ['Admin', 'SST', 'Gerente']:
        st.warning("⚠️ Solo personal autorizado puede programar capacitaciones")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            titulo = st.text_input("Título de la Capacitación")
            tema = st.selectbox("Tema", [
                "Uso de EPP",
                "Prevención de Riesgos",
                "Primeros Auxilios",
                "Manejo de Extintores",
                "Trabajo en Altura",
                "Espacios Confinados",
                "Ergonomía",
                "Manipulación Manual de Cargas",
                "Seguridad Eléctrica",
                "Otro"
            ])
            if tema == "Otro":
                tema_otro = st.text_input("Especificar tema")
                tema = tema_otro
            
            fecha_programada = st.date_input("Fecha", datetime.now() + timedelta(days=7))
            hora_inicio = st.time_input("Hora de Inicio", datetime.strptime("09:00", "%H:%M").time())
            hora_fin = st.time_input("Hora de Fin", datetime.strptime("11:00", "%H:%M").time())
        
        with col2:
            instructor = st.text_input("Instructor")
            lugar = st.text_input("Lugar", value="Sala de Capacitaciones")
            cupo_maximo = st.number_input("Cupo Máximo", min_value=5, max_value=100, value=20)
            modalidad = st.selectbox("Modalidad", ["Presencial", "Virtual", "Híbrida"])
            obligatoria = st.checkbox("Capacitación Obligatoria", value=True)
        
        descripcion = st.text_area("Descripción y Objetivos", height=100)
        
        materiales = st.text_area("Materiales Requeridos", 
                                 placeholder="Ej: Laptop, proyector, manual impreso...")
        
        if st.button("📅 Programar Capacitación", type="primary", use_container_width=True):
            if not titulo or not instructor:
                st.error("⚠️ Completa los campos obligatorios")
            else:
                datos = {
                    'codigo': f"CAP-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    'titulo': titulo,
                    'tema': tema,
                    'descripcion': descripcion,
                    'fecha_programada': fecha_programada.isoformat(),
                    'hora_inicio': hora_inicio.strftime("%H:%M"),
                    'hora_fin': hora_fin.strftime("%H:%M"),
                    'instructor': instructor,
                    'lugar': lugar,
                    'modalidad': modalidad,
                    'cupo_maximo': cupo_maximo,
                    'obligatoria': obligatoria,
                    'materiales': materiales,
                    'estado': 'programada',
                    'creado_por_id': user['id']
                }
                
                try:
                    db.table('capacitaciones').insert(datos).execute()
                    st.success(f"✅ Capacitación {datos['codigo']} programada exitosamente")
                    st.balloons()
                except Exception as e:
                    st.error(f"Error: {str(e)}")

with tab2:
    st.subheader("👥 Mis Capacitaciones")
    
    # Capacitaciones disponibles para inscripción
    st.write("**📋 Capacitaciones Disponibles**")
    
    try:
        # Obtener capacitaciones futuras
        capacitaciones = db.table('capacitaciones').select('*').gte(
            'fecha_programada', datetime.now().date().isoformat()
        ).eq('estado', 'programada').order('fecha_programada').execute()
        
        if capacitaciones.data:
            for cap in capacitaciones.data:
                with st.expander(f"📚 {cap['titulo']} - {cap['fecha_programada']}"):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"**Tema:** {cap['tema']}")
                        st.write(f"**Fecha:** {cap['fecha_programada']}")
                        st.write(f"**Horario:** {cap['hora_inicio']} - {cap['hora_fin']}")
                        st.write(f"**Instructor:** {cap['instructor']}")
                        st.write(f"**Lugar:** {cap['lugar']} ({cap['modalidad']})")
                        st.write(f"**Descripción:** {cap.get('descripcion', 'N/A')}")
                        
                        if cap.get('obligatoria'):
                            st.warning("⚠️ Capacitación Obligatoria")
                    
                    with col2:
                        # Verificar si ya está inscrito
                        inscrito = db.table('capacitacion_asistentes').select('*').eq(
                            'capacitacion_id', cap['id']
                        ).eq('usuario_id', user['id']).execute()
                        
                        if inscrito.data:
                            st.success("✅ Ya inscrito")
                        else:
                            if st.button(f"📝 Inscribirse", key=f"inscribir_{cap['id']}"):
                                try:
                                    db.table('capacitacion_asistentes').insert({
                                        'capacitacion_id': cap['id'],
                                        'usuario_id': user['id'],
                                        'estado': 'inscrito'
                                    }).execute()
                                    st.success("✅ Inscripción exitosa")
                                    st.rerun()
                                except Exception as e:
                                    st.error(f"Error: {str(e)}")
        else:
            st.info("No hay capacitaciones programadas")
    except Exception as e:
        st.error(f"Error: {str(e)}")
    
    st.divider()
    
    # Mis capacitaciones inscritas
    st.write("**📖 Mis Capacitaciones Inscritas**")
    
    try:
        mis_caps = db.table('capacitacion_asistentes').select(
            '*, capacitaciones(*)'
        ).eq('usuario_id', user['id']).execute()
        
        if mis_caps.data:
            for item in mis_caps.data:
                cap = item['capacitaciones']
                estado = item['estado']
                
                col1, col2, col3 = st.columns([3, 1, 1])
                
                with col1:
                    st.write(f"**{cap['titulo']}**")
                    st.caption(f"{cap['fecha_programada']} | {cap['hora_inicio']}-{cap['hora_fin']}")
                
                with col2:
                    if estado == 'inscrito':
                        st.info("📝 Inscrito")
                    elif estado == 'asistio':
                        st.success("✅ Asistió")
                    elif estado == 'no_asistio':
                        st.error("❌ No asistió")
                
                with col3:
                    if item.get('certificado_url'):
                        st.download_button("📜 Certificado", 
                                         data="", 
                                         file_name=f"certificado_{cap['codigo']}.pdf")
        else:
            st.info("No estás inscrito en ninguna capacitación")
    except Exception as e:
        st.error(f"Error: {str(e)}")

with tab3:
    if user['rol'] not in ['Admin', 'SST', 'Gerente']:
        st.warning("⚠️ Acceso restringido")
    else:
        st.subheader("📊 Gestión de Capacitaciones")
        
        try:
            todas_caps = db.table('capacitaciones').select('*').order(
                'fecha_programada', desc=True
            ).limit(20).execute()
            
            if todas_caps.data:
                for cap in todas_caps.data:
                    with st.expander(f"{cap['codigo']} - {cap['titulo']}"):
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write(f"**Estado:** {cap['estado']}")
                            st.write(f"**Fecha:** {cap['fecha_programada']}")
                            st.write(f"**Instructor:** {cap['instructor']}")
                        
                        with col2:
                            # Contar inscritos
                            inscritos = db.table('capacitacion_asistentes').select(
                                '*', count='exact'
                            ).eq('capacitacion_id', cap['id']).execute()
                            
                            total_inscritos = inscritos.count if inscritos.count else 0
                            st.metric("Inscritos", f"{total_inscritos}/{cap['cupo_maximo']}")
                        
                        # Acciones
                        col1, col2, col3 = st.columns(3)
                        
                        with col1:
                            if st.button("✏️ Editar", key=f"edit_{cap['id']}"):
                                st.info("Función en desarrollo")
                        
                        with col2:
                            if cap['estado'] == 'programada':
                                if st.button("✅ Completar", key=f"complete_{cap['id']}"):
                                    db.table('capacitaciones').update({
                                        'estado': 'completada'
                                    }).eq('id', cap['id']).execute()
                                    st.success("Capacitación completada")
                                    st.rerun()
                        
                        with col3:
                            if st.button("❌ Cancelar", key=f"cancel_{cap['id']}"):
                                db.table('capacitaciones').update({
                                    'estado': 'cancelada'
                                }).eq('id', cap['id']).execute()
                                st.warning("Capacitación cancelada")
                                st.rerun()
            else:
                st.info("No hay capacitaciones registradas")
        except Exception as e:
            st.error(f"Error: {str(e)}")
