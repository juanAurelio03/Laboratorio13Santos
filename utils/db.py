import os
from supabase import create_client, Client
from dotenv import load_dotenv

load_dotenv()

def init_supabase() -> Client:
    url = os.getenv('SUPABASE_URL')
    key = os.getenv('SUPABASE_KEY')
    return create_client(url, key)

def get_riesgos(db, area=None):
    query = db.table('riesgos').select('*')
    if area:
        query = query.eq('area', area)
    return query.order('created_at', desc=True).execute().data

def crear_riesgo(db, datos):
    return db.table('riesgos').insert(datos).execute()

def get_incidentes(db, estado=None):
    query = db.table('incidentes').select('*')
    if estado:
        query = query.eq('estado', estado)
    return query.order('fecha_ocurrencia', desc=True).execute().data

def crear_incidente(db, datos):
    return db.table('incidentes').insert(datos).execute()
