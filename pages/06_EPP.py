import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from utils.db import init_supabase
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

st.title("🦺 Gestión de EPP")
st.write("Equipos de Protección Personal")

tab1, tab2, tab3, tab4 = st.tabs(["📦 Inventario", "➕ Registrar EPP", "⚠️ Alertas", "📊 Reportes"])

with tab1:
    st.subheader("📦 Inventario de EPP")
    
    # Filtros
    col1, col2, col3 = st.columns(3)
    with col1:
        filtro_tipo = st.selectbox("Tipo", ["Todos", "Casco", "Guantes", "Lentes", 
                                            "Botas", "Arnés", "Respirador", "Protector Auditivo"])
    with col2:
        filtro_estado = st.selectbox("Estado", ["Todos", "Activo", "Vencido", "En Mantenimiento"])
    with col3:
        filtro_area = st.selectbox("Área", ["Todas", "Producción", "Almacén", "Mantenimiento"])
    
    try:
        query = db.table('epp').select('*, usuarios(nombre)')
        
        if filtro_tipo != "Todos":
            query = query.eq('tipo', filtro_tipo)
        if filtro_estado != "Todos":
            query = query.eq('estado', filtro_estado.lower())
        if filtro_area != "Todas":
            query = query.eq('area', filtro_area)
        
        epp_list = query.order('fecha_vencimiento').execute()
        
        if epp_list.data:
            for epp in epp_list.data:
                # Calcular días hasta vencimiento
                dias_vencimiento = (datetime.fromisoformat(epp['fecha_vencimiento']).date() - datetime.now().date()).days
                
                # Color según estado
                if dias_vencimiento < 0:
                    color = "🔴"
                    estado_texto = "VENCIDO"
                elif dias_vencimiento <= 7:
                    color = "🟠"
                    estado_texto = "VENCE PRONTO"
                elif dias_vencimiento <= 30:
                    color = "🟡"
                    estado_texto = "PRÓXIMO A VENCER"
                else:
                    color = "🟢"
                    estado_texto = "VIGENTE"
                
                with st.expander(f"{color} {epp['nombre']} - {epp['tipo']} ({estado_texto})"):
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.write(f"**Código:** {epp['codigo']}")
                        st.write(f"**Tipo:** {epp['tipo']}")
                        st.write(f"**Marca:** {epp.get('marca', 'N/A')}")
                        st.write(f"**Modelo:** {epp.get('modelo', 'N/A')}")
                    
                    with col2:
                        st.write(f"**Área:** {epp['area']}")
                        st.write(f"**Cantidad:** {epp['cantidad']}")
                        st.write(f"**Estado:** {epp['estado']}")
                        responsable = epp.get('usuarios', {})
                        st.write(f"**Responsable:** {responsable.get('nombre', 'N/A') if responsable else 'N/A'}")
                    
                    with col3:
                        st.write(f"**Fecha Adquisición:** {epp.get('fecha_adquisicion', 'N/A')}")
                        st.write(f"**Fecha Vencimiento:** {epp['fecha_vencimiento']}")
                        st.write(f"**Días restantes:** {dias_vencimiento if dias_vencimiento > 0 else 0}")
                    
                    # Acciones
                    col1, col2, col3 = st.columns(3)
                    with col1:
                        if st.button("✏️ Editar", key=f"edit_{epp['id']}"):
                            st.session_state[f'editing_{epp["id"]}'] = True
                    with col2:
                        if st.button("🔄 Renovar", key=f"renew_{epp['id']}"):
                            nueva_fecha = datetime.now() + timedelta(days=365)
                            db.table('epp').update({
                                'fecha_vencimiento': nueva_fecha.date().isoformat(),
                                'estado': 'activo'
                            }).eq('id', epp['id']).execute()
                            st.success("EPP renovado")
                            st.rerun()
                    with col3:
                        if st.button("🗑️ Dar de Baja", key=f"delete_{epp['id']}"):
                            db.table('epp').update({
                                'estado': 'dado_de_baja'
                            }).eq('id', epp['id']).execute()
                            st.warning("EPP dado de baja")
                            st.rerun()
        else:
            st.info("No hay EPP registrados")
    except Exception as e:
        st.error(f"Error: {str(e)}")

with tab2:
    st.subheader("➕ Registrar Nuevo EPP")
    
    col1, col2 = st.columns(2)
    
    with col1:
        nombre = st.text_input("Nombre del EPP")
        tipo = st.selectbox("Tipo", [
            "Casco", "Guantes", "Lentes", "Botas", "Arnés", 
            "Respirador", "Protector Auditivo", "Chaleco", "Mascarilla", "Otro"
        ])
        marca = st.text_input("Marca")
        modelo = st.text_input("Modelo")
        area = st.selectbox("Área Asignada", 
                           ["Producción", "Almacén", "Mantenimiento", "Oficina", "General"])
    
    with col2:
        cantidad = st.number_input("Cantidad", min_value=1, value=1)
        fecha_adquisicion = st.date_input("Fecha de Adquisición", datetime.now())
        fecha_vencimiento = st.date_input("Fecha de Vencimiento", 
                                         datetime.now() + timedelta(days=365))
        
        # Seleccionar responsable
        try:
            usuarios = db.table('usuarios').select('id, nombre').execute()
            if usuarios.data:
                responsable_options = {u['nombre']: u['id'] for u in usuarios.data}
                responsable_nombre = st.selectbox("Responsable", list(responsable_options.keys()))
                responsable_id = responsable_options[responsable_nombre]
            else:
                responsable_id = user['id']
        except:
            responsable_id = user['id']
    
    observaciones = st.text_area("Observaciones", placeholder="Notas adicionales...")
    
    if st.button("💾 Registrar EPP", type="primary", use_container_width=True):
        if not nombre or not tipo:
            st.error("⚠️ Completa los campos obligatorios")
        else:
            datos = {
                'codigo': f"EPP-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                'nombre': nombre,
                'tipo': tipo,
                'marca': marca,
                'modelo': modelo,
                'area': area,
                'cantidad': cantidad,
                'fecha_adquisicion': fecha_adquisicion.isoformat(),
                'fecha_vencimiento': fecha_vencimiento.isoformat(),
                'responsable_id': responsable_id,
                'observaciones': observaciones,
                'estado': 'activo'
            }
            
            try:
                db.table('epp').insert(datos).execute()
                st.success(f"✅ EPP {datos['codigo']} registrado exitosamente")
                st.balloons()
            except Exception as e:
                st.error(f"Error: {str(e)}")

with tab3:
    st.subheader("⚠️ Alertas de Vencimiento")
    
    try:
        # EPP vencidos
        vencidos = db.table('epp').select('*, usuarios(nombre)').lt(
            'fecha_vencimiento', datetime.now().date().isoformat()
        ).eq('estado', 'activo').execute()
        
        if vencidos.data:
            st.error(f"🔴 **{len(vencidos.data)} EPP VENCIDOS**")
            for epp in vencidos.data:
                st.write(f"- {epp['nombre']} ({epp['tipo']}) - Vencido: {epp['fecha_vencimiento']}")
        
        # EPP por vencer (próximos 30 días)
        fecha_limite = (datetime.now() + timedelta(days=30)).date().isoformat()
        por_vencer = db.table('epp').select('*, usuarios(nombre)').gte(
            'fecha_vencimiento', datetime.now().date().isoformat()
        ).lte('fecha_vencimiento', fecha_limite).eq('estado', 'activo').execute()
        
        if por_vencer.data:
            st.warning(f"🟡 **{len(por_vencer.data)} EPP por vencer en 30 días**")
            for epp in por_vencer.data:
                dias = (datetime.fromisoformat(epp['fecha_vencimiento']).date() - datetime.now().date()).days
                st.write(f"- {epp['nombre']} ({epp['tipo']}) - Vence en {dias} días")
        
        if not vencidos.data and not por_vencer.data:
            st.success("✅ No hay alertas de vencimiento")
    except Exception as e:
        st.error(f"Error: {str(e)}")

with tab4:
    st.subheader("📊 Reportes de EPP")
    
    try:
        todos_epp = db.table('epp').select('*').execute()
        
        if todos_epp.data:
            df = pd.DataFrame(todos_epp.data)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total EPP", len(df))
            
            with col2:
                activos = len(df[df['estado'] == 'activo'])
                st.metric("Activos", activos)
            
            with col3:
                vencidos = len(df[pd.to_datetime(df['fecha_vencimiento']) < datetime.now()])
                st.metric("Vencidos", vencidos, delta_color="inverse")
            
            with col4:
                total_cantidad = df['cantidad'].sum()
                st.metric("Unidades Totales", total_cantidad)
            
            st.divider()
            
            # Gráfico por tipo
            st.write("**EPP por Tipo**")
            tipo_counts = df['tipo'].value_counts()
            st.bar_chart(tipo_counts)
            
            st.divider()
            
            # Gráfico por área
            st.write("**EPP por Área**")
            area_counts = df['area'].value_counts()
            st.bar_chart(area_counts)
        else:
            st.info("No hay datos suficientes")
    except Exception as e:
        st.error(f"Error: {str(e)}")
