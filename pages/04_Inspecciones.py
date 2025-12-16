import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from utils.db import init_supabase
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

st.title("🔍 Inspecciones de Seguridad")

# Tabs para organizar
tab1, tab2, tab3 = st.tabs(["📝 Nueva Inspección", "📋 Historial", "📊 Estadísticas"])

with tab1:
    st.subheader("Registrar Nueva Inspección")
    
    col1, col2 = st.columns(2)
    
    with col1:
        tipo_inspeccion = st.selectbox(
            "Tipo de Inspección",
            ["Inspección Planeada", "Inspección Inopinada", "Inspección de Equipos", 
             "Inspección de EPP", "Inspección de Instalaciones"]
        )
        area = st.selectbox("Área Inspeccionada", 
                           ["Producción", "Almacén", "Oficina", "Mantenimiento", "Comedor"])
        fecha_inspeccion = st.date_input("Fecha de Inspección", datetime.now())
        inspector = st.text_input("Inspector", value=user['nombre'])
    
    with col2:
        hallazgos = st.text_area("Hallazgos", height=100, 
                                placeholder="Describe los hallazgos encontrados...")
        nivel_cumplimiento = st.slider("Nivel de Cumplimiento (%)", 0, 100, 80)
        requiere_accion = st.checkbox("Requiere Acción Correctiva")
        
        if requiere_accion:
            accion_correctiva = st.text_area("Acción Correctiva Propuesta", height=80)
            plazo = st.date_input("Plazo de Implementación", 
                                 datetime.now() + timedelta(days=7))
    
    st.divider()
    
    # Checklist de inspección
    st.subheader("📋 Checklist de Verificación")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.write("**Orden y Limpieza**")
        orden = st.checkbox("Área ordenada")
        limpieza = st.checkbox("Área limpia")
        residuos = st.checkbox("Residuos clasificados")
    
    with col2:
        st.write("**Equipos y Herramientas**")
        equipos_ok = st.checkbox("Equipos en buen estado")
        herramientas_ok = st.checkbox("Herramientas adecuadas")
        mantenimiento = st.checkbox("Mantenimiento al día")
    
    with col3:
        st.write("**Señalización y EPP**")
        señalizacion = st.checkbox("Señalización visible")
        epp_disponible = st.checkbox("EPP disponible")
        epp_uso = st.checkbox("Personal usa EPP")
    
    # Fotos de evidencia
    st.divider()
    st.subheader("📷 Evidencia Fotográfica")
    fotos = st.file_uploader("Subir fotos de la inspección", 
                            type=['jpg', 'jpeg', 'png'], 
                            accept_multiple_files=True)
    
    if st.button("💾 Guardar Inspección", type="primary", use_container_width=True):
        if not hallazgos:
            st.error("⚠️ Debes describir los hallazgos")
        else:
            checklist = {
                'orden': orden,
                'limpieza': limpieza,
                'residuos': residuos,
                'equipos_ok': equipos_ok,
                'herramientas_ok': herramientas_ok,
                'mantenimiento': mantenimiento,
                'señalizacion': señalizacion,
                'epp_disponible': epp_disponible,
                'epp_uso': epp_uso
            }
            
            datos = {
                'codigo': f"INSP-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                'tipo': tipo_inspeccion,
                'area': area,
                'fecha_inspeccion': fecha_inspeccion.isoformat(),
                'inspector': inspector,
                'hallazgos': hallazgos,
                'nivel_cumplimiento': nivel_cumplimiento,
                'requiere_accion': requiere_accion,
                'accion_correctiva': accion_correctiva if requiere_accion else None,
                'plazo_accion': plazo.isoformat() if requiere_accion else None,
                'checklist': str(checklist),
                'inspector_id': user['id'],
                'estado': 'completada'
            }
            
            try:
                db.table('inspecciones').insert(datos).execute()
                st.success(f"✅ Inspección {datos['codigo']} registrada exitosamente")
                st.balloons()
            except Exception as e:
                st.error(f"Error: {str(e)}")

with tab2:
    st.subheader("📋 Historial de Inspecciones")
    
    # Filtros
    col1, col2, col3 = st.columns(3)
    with col1:
        filtro_area = st.selectbox("Filtrar por Área", 
                                   ["Todas", "Producción", "Almacén", "Oficina", "Mantenimiento"])
    with col2:
        filtro_tipo = st.selectbox("Filtrar por Tipo", 
                                   ["Todos", "Inspección Planeada", "Inspección Inopinada"])
    with col3:
        filtro_accion = st.selectbox("Filtrar", 
                                     ["Todas", "Requieren Acción", "Sin Acción"])
    
    try:
        query = db.table('inspecciones').select('*')
        
        if filtro_area != "Todas":
            query = query.eq('area', filtro_area)
        if filtro_tipo != "Todos":
            query = query.eq('tipo', filtro_tipo)
        if filtro_accion == "Requieren Acción":
            query = query.eq('requiere_accion', True)
        elif filtro_accion == "Sin Acción":
            query = query.eq('requiere_accion', False)
        
        inspecciones = query.order('fecha_inspeccion', desc=True).limit(50).execute()
        
        if inspecciones.data:
            df = pd.DataFrame(inspecciones.data)
            df_display = df[['codigo', 'tipo', 'area', 'fecha_inspeccion', 
                           'nivel_cumplimiento', 'requiere_accion', 'estado']].copy()
            
            st.dataframe(df_display, use_container_width=True, hide_index=True)
            st.caption(f"Total: {len(inspecciones.data)} inspecciones")
        else:
            st.info("No hay inspecciones registradas")
    except Exception as e:
        st.error(f"Error al cargar inspecciones: {str(e)}")

with tab3:
    st.subheader("📊 Estadísticas de Inspecciones")
    
    try:
        inspecciones = db.table('inspecciones').select('*').execute()
        
        if inspecciones.data:
            df = pd.DataFrame(inspecciones.data)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                total = len(df)
                st.metric("Total Inspecciones", total)
            
            with col2:
                con_accion = len(df[df['requiere_accion'] == True])
                st.metric("Requieren Acción", con_accion, 
                         delta=f"{(con_accion/total*100):.1f}%")
            
            with col3:
                cumplimiento_promedio = df['nivel_cumplimiento'].mean()
                st.metric("Cumplimiento Promedio", f"{cumplimiento_promedio:.1f}%")
            
            with col4:
                este_mes = len(df[pd.to_datetime(df['fecha_inspeccion']).dt.month == datetime.now().month])
                st.metric("Este Mes", este_mes)
            
            st.divider()
            
            # Gráfico por área
            st.write("**Inspecciones por Área**")
            area_counts = df['area'].value_counts()
            st.bar_chart(area_counts)
            
        else:
            st.info("No hay datos suficientes para mostrar estadísticas")
    except Exception as e:
        st.error(f"Error: {str(e)}")
