import streamlit as st
import pandas as pd
from datetime import datetime
from utils.db import init_supabase
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

st.title("📁 Gestión Documental SST")

tab1, tab2, tab3 = st.tabs(["📄 Documentos", "➕ Subir Documento", "📊 Estadísticas"])

with tab1:
    st.subheader("📄 Repositorio de Documentos")
    
    # Filtros
    col1, col2, col3 = st.columns(3)
    with col1:
        filtro_categoria = st.selectbox("Categoría", [
            "Todos",
            "Políticas SST",
            "Procedimientos",
            "Instructivos",
            "Registros",
            "Certificados",
            "Normativa Legal",
            "IPERC",
            "Planes de Emergencia",
            "Auditorías",
            "Otro"
        ])
    
    with col2:
        filtro_estado = st.selectbox("Estado", ["Todos", "Vigente", "Vencido", "En Revisión"])
    
    with col3:
        buscar = st.text_input("🔍 Buscar", placeholder="Nombre del documento...")
    
    try:
        query = db.table('documentos').select('*, usuarios(nombre)')
        
        if filtro_categoria != "Todos":
            query = query.eq('categoria', filtro_categoria)
        if filtro_estado != "Todos":
            query = query.eq('estado', filtro_estado.lower())
        
        documentos = query.order('fecha_subida', desc=True).execute()
        
        if documentos.data:
            # Filtrar por búsqueda
            docs_filtrados = documentos.data
            if buscar:
                docs_filtrados = [d for d in docs_filtrados if buscar.lower() in d['nombre'].lower()]
            
            for doc in docs_filtrados:
                with st.expander(f"📄 {doc['nombre']}"):
                    col1, col2 = st.columns([2, 1])
                    
                    with col1:
                        st.write(f"**Código:** {doc['codigo']}")
                        st.write(f"**Categoría:** {doc['categoria']}")
                        st.write(f"**Versión:** {doc.get('version', '1.0')}")
                        st.write(f"**Descripción:** {doc.get('descripcion', 'N/A')}")
                        st.write(f"**Fecha de Subida:** {doc['fecha_subida']}")
                        
                        if doc.get('fecha_vigencia'):
                            st.write(f"**Vigente hasta:** {doc['fecha_vigencia']}")
                        
                        subido_por = doc.get('usuarios', {})
                        st.write(f"**Subido por:** {subido_por.get('nombre', 'N/A') if subido_por else 'N/A'}")
                    
                    with col2:
                        estado = doc['estado']
                        if estado == 'vigente':
                            st.success("✅ Vigente")
                        elif estado == 'vencido':
                            st.error("🔴 Vencido")
                        else:
                            st.warning("⚠️ En Revisión")
                        
                        st.write(f"**Tamaño:** {doc.get('tamaño_kb', 0)} KB")
                        st.write(f"**Formato:** {doc.get('formato', 'PDF')}")
                    
                    # Acciones
                    col1, col2, col3, col4 = st.columns(4)
                    
                    with col1:
                        if st.button("📥 Descargar", key=f"download_{doc['id']}"):
                            st.info("Función de descarga en desarrollo")
                    
                    with col2:
                        if st.button("👁️ Ver", key=f"view_{doc['id']}"):
                            st.info("Visor de documentos en desarrollo")
                    
                    with col3:
                        if user['rol'] in ['Admin', 'SST']:
                            if st.button("✏️ Editar", key=f"edit_{doc['id']}"):
                                st.info("Edición en desarrollo")
                    
                    with col4:
                        if user['rol'] in ['Admin', 'SST']:
                            if st.button("🗑️ Eliminar", key=f"delete_{doc['id']}"):
                                db.table('documentos').delete().eq('id', doc['id']).execute()
                                st.warning("Documento eliminado")
                                st.rerun()
        else:
            st.info("No hay documentos registrados")
    except Exception as e:
        st.error(f"Error: {str(e)}")

with tab2:
    st.subheader("➕ Subir Nuevo Documento")
    
    if user['rol'] not in ['Admin', 'SST', 'Gerente']:
        st.warning("⚠️ Solo personal autorizado puede subir documentos")
    else:
        col1, col2 = st.columns(2)
        
        with col1:
            nombre = st.text_input("Nombre del Documento")
            categoria = st.selectbox("Categoría", [
                "Políticas SST",
                "Procedimientos",
                "Instructivos",
                "Registros",
                "Certificados",
                "Normativa Legal",
                "IPERC",
                "Planes de Emergencia",
                "Auditorías",
                "Otro"
            ])
            version = st.text_input("Versión", value="1.0")
            descripcion = st.text_area("Descripción", height=100)
        
        with col2:
            fecha_vigencia = st.date_input("Fecha de Vigencia (opcional)", 
                                          value=None)
            requiere_revision = st.checkbox("Requiere Revisión Periódica")
            
            if requiere_revision:
                frecuencia_revision = st.selectbox("Frecuencia de Revisión", [
                    "Mensual", "Trimestral", "Semestral", "Anual"
                ])
            
            tags = st.text_input("Etiquetas (separadas por coma)", 
                                placeholder="ej: seguridad, procedimiento, obligatorio")
        
        archivo = st.file_uploader("Seleccionar Archivo", 
                                   type=['pdf', 'doc', 'docx', 'xlsx', 'jpg', 'png'])
        
        if st.button("📤 Subir Documento", type="primary", use_container_width=True):
            if not nombre or not archivo:
                st.error("⚠️ Completa los campos obligatorios")
            else:
                # En producción, aquí subirías el archivo a Supabase Storage
                datos = {
                    'codigo': f"DOC-{datetime.now().strftime('%Y%m%d%H%M%S')}",
                    'nombre': nombre,
                    'categoria': categoria,
                    'version': version,
                    'descripcion': descripcion,
                    'fecha_subida': datetime.now().isoformat(),
                    'fecha_vigencia': fecha_vigencia.isoformat() if fecha_vigencia else None,
                    'requiere_revision': requiere_revision,
                    'frecuencia_revision': frecuencia_revision if requiere_revision else None,
                    'tags': tags,
                    'formato': archivo.name.split('.')[-1].upper(),
                    'tamaño_kb': archivo.size // 1024,
                    'estado': 'vigente',
                    'subido_por_id': user['id'],
                    'url_archivo': f"/storage/documentos/{archivo.name}"  # Placeholder
                }
                
                try:
                    db.table('documentos').insert(datos).execute()
                    st.success(f"✅ Documento {datos['codigo']} subido exitosamente")
                    st.balloons()
                except Exception as e:
                    st.error(f"Error: {str(e)}")

with tab3:
    st.subheader("📊 Estadísticas Documentales")
    
    try:
        todos_docs = db.table('documentos').select('*').execute()
        
        if todos_docs.data:
            df = pd.DataFrame(todos_docs.data)
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Total Documentos", len(df))
            
            with col2:
                vigentes = len(df[df['estado'] == 'vigente'])
                st.metric("Vigentes", vigentes)
            
            with col3:
                vencidos = len(df[df['estado'] == 'vencido'])
                st.metric("Vencidos", vencidos, delta_color="inverse")
            
            with col4:
                tamaño_total = df['tamaño_kb'].sum() / 1024  # MB
                st.metric("Tamaño Total", f"{tamaño_total:.1f} MB")
            
            st.divider()
            
            # Gráfico por categoría
            st.write("**Documentos por Categoría**")
            cat_counts = df['categoria'].value_counts()
            st.bar_chart(cat_counts)
            
            st.divider()
            
            # Documentos recientes
            st.write("**Documentos Recientes**")
            recientes = df.sort_values('fecha_subida', ascending=False).head(5)
            st.dataframe(recientes[['codigo', 'nombre', 'categoria', 'fecha_subida']], 
                        use_container_width=True, hide_index=True)
        else:
            st.info("No hay datos suficientes")
    except Exception as e:
        st.error(f"Error: {str(e)}")
