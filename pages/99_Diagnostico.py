import streamlit as st
import bcrypt
from utils.db import init_supabase

st.title("🔍 Verificador de Conexión y Contraseñas")

st.write("Este script verifica la conexión a Supabase y las contraseñas")

if st.button("🚀 Ejecutar Diagnóstico"):
    with st.spinner("Verificando..."):
        try:
            # Conectar a Supabase
            db = init_supabase()
            st.success("✅ Conexión a Supabase exitosa")
            
            # Buscar usuario admin
            response = db.table('usuarios').select('*').eq('email', 'admin@sst.com').execute()
            
            if response.data:
                user = response.data[0]
                st.success(f"✅ Usuario encontrado: {user['email']}")
                
                st.write("**Datos del usuario:**")
                st.json({
                    "email": user['email'],
                    "nombre": user.get('nombre', 'N/A'),
                    "rol": user.get('rol', 'N/A'),
                    "area": user.get('area', 'N/A')
                })
                
                # Mostrar hash
                hash_almacenado = user.get('contraseña_hash', '')
                st.write(f"**Hash almacenado:** `{hash_almacenado[:30]}...`")
                st.write(f"**Longitud del hash:** {len(hash_almacenado)} caracteres")
                
                # Verificar contraseña
                st.write("---")
                st.write("**Probando contraseña 'password123':**")
                
                try:
                    resultado = bcrypt.checkpw('password123'.encode(), hash_almacenado.encode())
                    if resultado:
                        st.success("✅ ¡La contraseña 'password123' es CORRECTA!")
                    else:
                        st.error("❌ La contraseña 'password123' NO coincide")
                        
                        # Generar nuevo hash
                        st.warning("Generando nuevo hash...")
                        nuevo_hash = bcrypt.hashpw('password123'.encode(), bcrypt.gensalt()).decode()
                        
                        st.code(f"UPDATE usuarios SET contraseña_hash = '{nuevo_hash}' WHERE email = 'admin@sst.com';", language="sql")
                        
                        st.info("Copia y ejecuta este SQL en Supabase para actualizar la contraseña")
                        
                except Exception as e:
                    st.error(f"Error al verificar: {str(e)}")
            else:
                st.error("❌ Usuario 'admin@sst.com' no encontrado")
                
                # Mostrar todos los usuarios
                st.write("**Usuarios disponibles:**")
                all_users = db.table('usuarios').select('email').execute()
                for u in all_users.data:
                    st.write(f"- {u['email']}")
                    
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.exception(e)
