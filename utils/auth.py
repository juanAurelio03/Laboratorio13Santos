import streamlit as st
import bcrypt
from utils.db import init_supabase

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def verify_password(password, hash_pwd):
    return bcrypt.checkpw(password.encode(), hash_pwd.encode())

def login_page():
    st.title("🛡️ Sistema Integral de SST - Perú")
    st.write("*Gestión de Seguridad y Salud en el Trabajo - Ley 29783*")
    st.divider()
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.subheader("Iniciar Sesión")
        
        email = st.text_input("Email", placeholder="tu@email.com")
        password = st.text_input("Contraseña", type="password")
        
        if st.button("Ingresar", use_container_width=True, type="primary"):
            if email and password:
                db = init_supabase()
                try:
                    response = db.table('usuarios').select('*').eq('email', email).execute()
                    
                    if response.data:
                        user = response.data[0]
                        if verify_password(password, user['contraseña_hash']):
                            st.session_state.user = {
                                'id': user['id'],
                                'email': user['email'],
                                'nombre': user['nombre'],
                                'rol': user['rol'],
                                'area': user['area']
                            }
                            st.rerun()
                        else:
                            st.error("❌ Contraseña incorrecta")
                    else:
                        st.error("❌ Usuario no encontrado")
                except Exception as e:
                    st.error(f"Error: {str(e)}")
            else:
                st.warning("⚠️ Completa todos los campos")
        
        st.divider()
        st.caption("📝 Datos de prueba:")
        st.caption("📧 admin@sst.com / 🔑 password123")
        st.caption("📧 supervisor@sst.com / 🔑 password123")

def logout():
    st.session_state.clear()
    st.rerun()

def check_session():
    if 'user' not in st.session_state:
        st.error("⚠️ Debes iniciar sesión")
        st.stop()
