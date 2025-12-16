"""
Script para verificar el hash de contraseña de Supabase
"""
import bcrypt

# Hash que tienes en Supabase (copiado de tu imagen)
hash_supabase = "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY"

print("🔍 VERIFICACIÓN DE CONTRASEÑA")
print("=" * 60)
print(f"\nHash en Supabase: {hash_supabase}")

# Probar diferentes contraseñas comunes
contraseñas_probar = [
    "password123",
    "Password123",
    "admin123",
    "123456",
    "admin",
    "sst123"
]

print("\n🔑 Probando contraseñas comunes...\n")

for pwd in contraseñas_probar:
    try:
        resultado = bcrypt.checkpw(pwd.encode(), hash_supabase.encode())
        if resultado:
            print(f"✅ ¡ENCONTRADA! La contraseña es: '{pwd}'")
            break
        else:
            print(f"❌ '{pwd}' - No coincide")
    except Exception as e:
        print(f"⚠️  Error al verificar '{pwd}': {str(e)}")

print("\n" + "=" * 60)

# Generar un nuevo hash para password123
print("\n📝 Generando nuevo hash para 'password123':")
nuevo_hash = bcrypt.hashpw("password123".encode(), bcrypt.gensalt()).decode()
print(f"\nNuevo hash: {nuevo_hash}")
print("\n💡 SQL para actualizar en Supabase:")
print(f"UPDATE usuarios SET contraseña_hash = '{nuevo_hash}' WHERE email = 'admin@sst.com';")
