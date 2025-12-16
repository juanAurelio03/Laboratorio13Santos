"""
Script para crear usuarios iniciales en Supabase
Ejecuta este script UNA VEZ para poblar la tabla de usuarios
"""
import bcrypt
from utils.db import init_supabase

def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

def crear_usuarios_iniciales():
    db = init_supabase()
    
    # Usuarios de prueba
    usuarios = [
        {
            'email': 'admin@sst.com',
            'contraseña_hash': hash_password('password123'),
            'nombre': 'Administrador SST',
            'rol': 'Admin',
            'area': 'Seguridad y Salud'
        },
        {
            'email': 'supervisor@sst.com',
            'contraseña_hash': hash_password('password123'),
            'nombre': 'Supervisor de Área',
            'rol': 'Supervisor',
            'area': 'Producción'
        },
        {
            'email': 'gerente@sst.com',
            'contraseña_hash': hash_password('password123'),
            'nombre': 'Gerente General',
            'rol': 'Gerente',
            'area': 'Gerencia'
        },
        {
            'email': 'trabajador@sst.com',
            'contraseña_hash': hash_password('password123'),
            'nombre': 'Trabajador de Planta',
            'rol': 'Trabajador',
            'area': 'Producción'
        }
    ]
    
    print("🔄 Creando usuarios en Supabase...")
    print("-" * 50)
    
    for usuario in usuarios:
        try:
            # Verificar si el usuario ya existe
            existe = db.table('usuarios').select('email').eq('email', usuario['email']).execute()
            
            if existe.data:
                print(f"⚠️  {usuario['email']} ya existe - OMITIDO")
            else:
                # Insertar usuario
                db.table('usuarios').insert(usuario).execute()
                print(f"✅ {usuario['email']} creado exitosamente")
                print(f"   Nombre: {usuario['nombre']}")
                print(f"   Rol: {usuario['rol']}")
                print(f"   Área: {usuario['area']}")
                print()
        except Exception as e:
            print(f"❌ Error al crear {usuario['email']}: {str(e)}")
            print()
    
    print("-" * 50)
    print("✅ Proceso completado")
    print("\n📝 CREDENCIALES DE ACCESO:")
    print("=" * 50)
    for usuario in usuarios:
        print(f"📧 Email: {usuario['email']}")
        print(f"🔑 Contraseña: password123")
        print(f"👤 Rol: {usuario['rol']}")
        print("-" * 50)

if __name__ == "__main__":
    print("🛡️  SISTEMA SST - CREACIÓN DE USUARIOS INICIALES")
    print("=" * 50)
    print()
    
    respuesta = input("¿Deseas crear los usuarios de prueba? (s/n): ")
    
    if respuesta.lower() == 's':
        try:
            crear_usuarios_iniciales()
        except Exception as e:
            print(f"\n❌ ERROR GENERAL: {str(e)}")
            print("\n⚠️  VERIFICA:")
            print("1. Que el archivo .env tenga las credenciales correctas de Supabase")
            print("2. Que la tabla 'usuarios' exista en Supabase con las columnas:")
            print("   - id (int8, primary key, auto-increment)")
            print("   - email (text, unique)")
            print("   - contraseña_hash (text)")
            print("   - nombre (text)")
            print("   - rol (text)")
            print("   - area (text)")
            print("   - created_at (timestamp, default: now())")
    else:
        print("❌ Operación cancelada")
