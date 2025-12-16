"""
Script de prueba para simular n8n localmente
Útil para desarrollo sin necesidad de instalar n8n
"""
from flask import Flask, request, jsonify
import json
from datetime import datetime

app = Flask(__name__)

# Contador de notificaciones
contador = {"incidentes": 0, "riesgos": 0}

@app.route('/webhook/reportar-incidente', methods=['POST'])
def webhook_incidente():
    """Simula el webhook de n8n para incidentes"""
    datos = request.json
    contador["incidentes"] += 1
    
    print("\n" + "="*60)
    print("🚨 NUEVO INCIDENTE RECIBIDO")
    print("="*60)
    print(f"Código: {datos.get('codigo')}")
    print(f"Título: {datos.get('titulo')}")
    print(f"Descripción: {datos.get('descripcion')}")
    print(f"Tipo: {datos.get('tipo')}")
    print(f"Área: {datos.get('area')}")
    print(f"Gravedad: {datos.get('gravedad')}")
    print(f"Lesionados: {datos.get('lesionados')}")
    print(f"Estado: {datos.get('estado')}")
    print("="*60)
    
    # Simular lógica de n8n
    gravedad = datos.get('gravedad', '')
    if gravedad in ['Grave', 'Muy Grave']:
        print("🔴 ALERTA: Incidente grave detectado")
        print("   → Notificando a gerencia...")
        print("   → Creando tarea urgente...")
    else:
        print("🟡 Incidente normal")
        print("   → Notificando al equipo SST...")
    
    print(f"\nTotal incidentes procesados: {contador['incidentes']}")
    print("="*60 + "\n")
    
    return jsonify({
        "success": True,
        "message": "Notificación enviada correctamente",
        "codigo": datos.get('codigo'),
        "gravedad": gravedad,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/webhook/crear-riesgo', methods=['POST'])
def webhook_riesgo():
    """Simula el webhook de n8n para riesgos"""
    datos = request.json
    contador["riesgos"] += 1
    
    print("\n" + "="*60)
    print("⚠️  NUEVO RIESGO RECIBIDO")
    print("="*60)
    print(f"Código: {datos.get('codigo')}")
    print(f"Descripción: {datos.get('descripcion')}")
    print(f"Área: {datos.get('area')}")
    print(f"Puesto: {datos.get('puesto_trabajo')}")
    print(f"Probabilidad: {datos.get('probabilidad')}/5")
    print(f"Severidad: {datos.get('severidad')}/5")
    print(f"Nivel: {datos.get('nivel_riesgo')}")
    print(f"Acciones: {datos.get('acciones_mitigacion')}")
    print("="*60)
    
    # Simular lógica de n8n
    nivel = datos.get('nivel_riesgo', '')
    if '🔴' in nivel or 'Alto' in nivel:
        print("🔴 ALERTA: Riesgo alto detectado")
        print("   → Notificando a gerencia...")
        print("   → Creando tarea con plazo 7 días...")
    else:
        print("🟡 Riesgo medio/bajo")
        print("   → Notificando al equipo SST...")
    
    print(f"\nTotal riesgos procesados: {contador['riesgos']}")
    print("="*60 + "\n")
    
    return jsonify({
        "success": True,
        "message": "Notificación enviada correctamente",
        "codigo": datos.get('codigo'),
        "nivel": nivel,
        "timestamp": datetime.now().isoformat()
    })

@app.route('/status', methods=['GET'])
def status():
    """Endpoint para verificar el estado del servidor"""
    return jsonify({
        "status": "running",
        "incidentes_procesados": contador["incidentes"],
        "riesgos_procesados": contador["riesgos"],
        "timestamp": datetime.now().isoformat()
    })

@app.route('/', methods=['GET'])
def home():
    """Página de inicio"""
    return f"""
    <html>
    <head>
        <title>Simulador n8n - SST</title>
        <style>
            body {{
                font-family: Arial, sans-serif;
                max-width: 800px;
                margin: 50px auto;
                padding: 20px;
                background: #f5f5f5;
            }}
            .container {{
                background: white;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            }}
            h1 {{
                color: #1e3a5f;
            }}
            .status {{
                background: #e8f5e9;
                padding: 15px;
                border-radius: 5px;
                margin: 20px 0;
            }}
            .endpoint {{
                background: #f5f5f5;
                padding: 10px;
                border-left: 4px solid #1e3a5f;
                margin: 10px 0;
                font-family: monospace;
            }}
            .counter {{
                font-size: 24px;
                font-weight: bold;
                color: #1e3a5f;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🔄 Simulador n8n - Sistema SST</h1>
            
            <div class="status">
                <h3>✅ Servidor Activo</h3>
                <p>Este servidor simula los webhooks de n8n para desarrollo local.</p>
            </div>
            
            <h3>📊 Estadísticas</h3>
            <p>Incidentes procesados: <span class="counter">{contador['incidentes']}</span></p>
            <p>Riesgos procesados: <span class="counter">{contador['riesgos']}</span></p>
            
            <h3>🔗 Endpoints Disponibles</h3>
            
            <div class="endpoint">
                <strong>POST</strong> http://localhost:5678/webhook/reportar-incidente
            </div>
            
            <div class="endpoint">
                <strong>POST</strong> http://localhost:5678/webhook/crear-riesgo
            </div>
            
            <div class="endpoint">
                <strong>GET</strong> http://localhost:5678/status
            </div>
            
            <h3>⚙️ Configuración</h3>
            <p>Actualiza tu archivo <code>.env</code> con:</p>
            <div class="endpoint">
                N8N_WEBHOOK_INCIDENTE=http://localhost:5678/webhook/reportar-incidente<br>
                N8N_WEBHOOK_RIESGO=http://localhost:5678/webhook/crear-riesgo
            </div>
            
            <h3>📝 Instrucciones</h3>
            <ol>
                <li>Deja este servidor corriendo</li>
                <li>Ejecuta Streamlit en otra terminal</li>
                <li>Reporta incidentes o riesgos desde la app</li>
                <li>Observa los logs en esta terminal</li>
            </ol>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    print("\n" + "="*60)
    print("🚀 SIMULADOR N8N - SISTEMA SST")
    print("="*60)
    print("\n📍 Servidor iniciado en: http://localhost:5678")
    print("\n🔗 Endpoints disponibles:")
    print("   • POST http://localhost:5678/webhook/reportar-incidente")
    print("   • POST http://localhost:5678/webhook/crear-riesgo")
    print("   • GET  http://localhost:5678/status")
    print("\n⚙️  Configuración:")
    print("   Actualiza tu .env con:")
    print("   N8N_WEBHOOK_INCIDENTE=http://localhost:5678/webhook/reportar-incidente")
    print("   N8N_WEBHOOK_RIESGO=http://localhost:5678/webhook/crear-riesgo")
    print("\n✅ Listo para recibir notificaciones de Streamlit")
    print("="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5678, debug=False)
