"""
Script de diagnóstico para verificar la conexión y datos en Supabase
"""
from utils.db import init_supabase
import bcrypt

def verificar_password(password, hash_pwd):
    try:
        return bcrypt.checkpw(password.encode(), hash_pwd.encode())
    except Exception as e:
        return False

def diagnostico():
    print("🔍 DIAGNÓSTICO DEL SISTEMA SST")
    print("=" * 60)
    
    # 1. Verificar conexión a Supabase
    print("\n1️⃣  Verificando conexión a Supabase...")
    try:
        db = init_supabase()
        print("   ✅ Conexión exitosa")
    except Exception as e:
        print(f"   ❌ Error de conexión: {str(e)}")
        return
    
    # 2. Verificar tabla usuarios
    print("\n2️⃣  Verificando tabla 'usuarios'...")
    try:
        response = db.table('usuarios').select('*').execute()
        print(f"   ✅ Tabla encontrada - {len(response.data)} usuarios registrados")
        
        if len(response.data) == 0:
            print("   ⚠️  La tabla está vacía, necesitas crear usuarios")
            return
        
        # 3. Mostrar usuarios
        print("\n3️⃣  Usuarios en la base de datos:")
        print("-" * 60)
        for idx, user in enumerate(response.data, 1):
            print(f"\n   Usuario #{idx}:")
            print(f"   📧 Email: {user.get('email', 'N/A')}")
            print(f"   👤 Nombre: {user.get('nombre', 'N/A')}")
            print(f"   🎭 Rol: {user.get('rol', 'N/A')}")
            print(f"   🏢 Área: {user.get('area', 'N/A')}")
            print(f"   🔑 Hash: {user.get('contraseña_hash', 'N/A')[:30]}...")
        
        # 4. Verificar usuario admin específico
        print("\n4️⃣  Buscando usuario 'admin@sst.com'...")
        admin_response = db.table('usuarios').select('*').eq('email', 'admin@sst.com').execute()
        
        if admin_response.data:
            admin = admin_response.data[0]
            print("   ✅ Usuario encontrado")
            print(f"   Email: {admin['email']}")
            print(f"   Nombre: {admin['nombre']}")
            print(f"   Rol: {admin['rol']}")
            
            # 5. Verificar contraseña
            print("\n5️⃣  Verificando contraseña 'password123'...")
            hash_almacenado = admin.get('contraseña_hash', '')
            
            print(f"   Hash almacenado: {hash_almacenado[:50]}...")
            print(f"   Longitud del hash: {len(hash_almacenado)} caracteres")
            
            # Verificar si es un hash bcrypt válido
            if hash_almacenado.startswith('$2b$') or hash_almacenado.startswith('$2a$'):
                print("   ✅ Formato de hash bcrypt válido")
                
                # Probar verificación
                es_valida = verificar_password('password123', hash_almacenado)
                if es_valida:
                    print("   ✅ La contraseña 'password123' es CORRECTA")
                else:
                    print("   ❌ La contraseña 'password123' NO coincide con el hash")
                    print("   ⚠️  SOLUCIÓN: Necesitas actualizar el hash en Supabase")
                    
                    # Generar nuevo hash
                    nuevo_hash = bcrypt.hashpw('password123'.encode(), bcrypt.gensalt()).decode()
                    print(f"\n   📝 Ejecuta este SQL en Supabase:")
                    print(f"   UPDATE usuarios SET contraseña_hash = '{nuevo_hash}' WHERE email = 'admin@sst.com';")
            else:
                print("   ❌ El hash NO tiene formato bcrypt válido")
                print("   ⚠️  Parece ser un hash diferente o texto plano")
                
                # Generar nuevo hash
                nuevo_hash = bcrypt.hashpw('password123'.encode(), bcrypt.gensalt()).decode()
                print(f"\n   📝 Ejecuta este SQL en Supabase:")
                print(f"   UPDATE usuarios SET contraseña_hash = '{nuevo_hash}' WHERE email = 'admin@sst.com';")
        else:
            print("   ❌ Usuario 'admin@sst.com' NO encontrado")
            print("   ⚠️  Verifica que el email sea exactamente 'admin@sst.com'")
        
    except Exception as e:
        print(f"   ❌ Error al consultar tabla: {str(e)}")
        print(f"\n   Detalles del error: {type(e).__name__}")
    
    print("\n" + "=" * 60)
    print("✅ Diagnóstico completado")

if __name__ == "__main__":
    diagnostico()
