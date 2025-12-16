import streamlit as st
import sys
from pathlib import Path

# Configuración inicial
st.set_page_config(
    page_title="Sistema SST - Perú",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos personalizados
st.markdown("""
    <style>
    .main {background-color: #f5f5f5;}
    .sidebar .sidebar-content {background-color: #1e3a5f;}
    h1 {color: #1e3a5f;}
    </style>
""", unsafe_allow_html=True)

# Importar módulos
sys.path.append(str(Path(__file__).parent))
from utils.auth import login_page, logout, check_session
from utils.db import init_supabase

# Inicializar Supabase
db = init_supabase()

# Verificar sesión
if 'user' not in st.session_state:
    login_page()
else:
    user = st.session_state.user
    rol = user['rol']
    
    # Sidebar
    st.sidebar.title(f"🛡️ Sistema SST")
    st.sidebar.write(f"**Usuario:** {user['nombre']}")
    st.sidebar.write(f"**Rol:** {rol}")
    st.sidebar.write(f"**Área:** {user['area']}")
    st.sidebar.divider()
    
    # Menú según rol
    if rol in ['Admin', 'Gerente', 'SST', 'Supervisor']:
        menu = st.sidebar.radio(
            "Navegación",
            ["📊 Dashboard", "⚠️ Riesgos", "🚨 Incidentes", "🔍 Inspecciones", 
             "📚 Capacitaciones", "🦺 EPP", "📁 Documental", "📊 Reportes", "👤 Mi Perfil"]
        )
    else:
        menu = st.sidebar.radio(
            "Navegación",
            ["🚨 Reportar Incidente", "📚 Mis Capacitaciones", "👤 Mi Perfil"]
        )
    
    st.sidebar.divider()
    if st.sidebar.button("🚪 Cerrar Sesión"):
        logout()
    
    # Rutas
    if menu == "📊 Dashboard":
        exec(open('pages/01_Dashboard.py', encoding='utf-8').read())
    
    elif menu == "⚠️ Riesgos":
        st.title("Gestión de Riesgos")
        exec(open('pages/02_Riesgos.py', encoding='utf-8').read())
    
    elif menu == "🚨 Incidentes" or menu == "🚨 Reportar Incidente":
        st.title("Reporte de Incidentes")
        exec(open('pages/03_Incidentes.py', encoding='utf-8').read())
    
    elif menu == "🔍 Inspecciones":
        exec(open('pages/04_Inspecciones.py', encoding='utf-8').read())
    
    elif menu == "📚 Capacitaciones" or menu == "📚 Mis Capacitaciones":
        exec(open('pages/05_Capacitaciones.py', encoding='utf-8').read())
    
    elif menu == "🦺 EPP":
        exec(open('pages/06_EPP.py', encoding='utf-8').read())
    
    elif menu == "📁 Documental":
        exec(open('pages/07_Documental.py', encoding='utf-8').read())
    
    elif menu == "📊 Reportes":
        exec(open('pages/08_Reportes.py', encoding='utf-8').read())
    
    elif menu == "👤 Mi Perfil":
        st.title("Mi Perfil")
        st.write(f"Email: {user['email']}")
        st.write(f"Rol: {rol}")
        st.write(f"Área: {user['area']}")
