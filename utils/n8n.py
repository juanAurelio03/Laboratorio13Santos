import requests
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

def disparar_webhook_incidente(datos_incidente):
    webhook_url = os.getenv('N8N_WEBHOOK_INCIDENTE')
    try:
        response = requests.post(webhook_url, json=datos_incidente, timeout=10)
        return response.status_code == 200
    except Exception as e:
        st.error(f"Error al notificar: {str(e)}")
        return False

def disparar_webhook_riesgo(datos_riesgo):
    webhook_url = os.getenv('N8N_WEBHOOK_RIESGO')
    try:
        response = requests.post(webhook_url, json=datos_riesgo, timeout=10)
        return response.status_code == 200
    except Exception as e:
        st.error(f"Error al notificar: {str(e)}")
        return False
