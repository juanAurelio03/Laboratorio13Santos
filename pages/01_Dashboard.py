import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
from utils.auth import check_session
from utils.db import init_supabase, get_riesgos, get_incidentes

check_session()

st.title("📊 Dashboard Principal SST")
st.write(f"Bienvenido, **{st.session_state.user['nombre']}** | Rol: {st.session_state.user['rol']}")

db = init_supabase()
user = st.session_state.user

# Obtener datos de todas las tablas
try:
    riesgos = get_riesgos(db)
    incidentes = get_incidentes(db)
    
    # Obtener datos adicionales
    capacitaciones = db.table('capacitaciones').select('*').execute().data or []
    epp = db.table('epp').select('*').execute().data or []
    inspecciones = db.table('inspecciones').select('*').execute().data or []
    documentos = db.table('documentos').select('*').execute().data or []
    
except Exception as e:
    st.error(f"Error al cargar datos: {str(e)}")
    riesgos, incidentes, capacitaciones, epp, inspecciones, documentos = [], [], [], [], [], []

# ============================================
# SECCIÓN 1: MÉTRICAS PRINCIPALES (KPIs)
# ============================================
st.subheader("📈 Indicadores Clave de Desempeño (KPIs)")

col1, col2, col3, col4, col5 = st.columns(5)

with col1:
    incidentes_abiertos = [i for i in incidentes if i.get('estado') == 'abierto']
    st.metric(
        "🚨 Incidentes Abiertos", 
        len(incidentes_abiertos),
        delta=f"{len(incidentes_abiertos) - len([i for i in incidentes if i.get('estado') == 'cerrado'])}",
        delta_color="inverse"
    )

with col2:
    riesgos_altos = [r for r in riesgos if '🔴' in r.get('nivel_riesgo', '') or 'Alto' in r.get('nivel_riesgo', '')]
    st.metric(
        "⚠️ Riesgos Altos", 
        len(riesgos_altos),
        delta=f"{len(riesgos_altos)}",
        delta_color="inverse"
    )

with col3:
    # EPP vencidos o por vencer
    epp_vencidos = 0
    if epp:
        hoy = datetime.now().date()
        for e in epp:
            if e.get('fecha_vencimiento'):
                fecha_venc = datetime.fromisoformat(e['fecha_vencimiento']).date() if isinstance(e['fecha_vencimiento'], str) else e['fecha_vencimiento']
                if fecha_venc < hoy:
                    epp_vencidos += 1
    
    st.metric(
        "🦺 EPP Vencidos", 
        epp_vencidos,
        delta=f"+{epp_vencidos}" if epp_vencidos > 0 else "0",
        delta_color="inverse"
    )

with col4:
    caps_programadas = [c for c in capacitaciones if c.get('estado') == 'programada']
    st.metric(
        "📚 Capacitaciones Programadas", 
        len(caps_programadas),
        delta=f"{len(caps_programadas)}"
    )

with col5:
    # Cumplimiento promedio de inspecciones
    if inspecciones:
        cumplimiento_promedio = sum([i.get('nivel_cumplimiento', 0) for i in inspecciones]) / len(inspecciones)
    else:
        cumplimiento_promedio = 0
    
    st.metric(
        "✅ Cumplimiento Promedio", 
        f"{cumplimiento_promedio:.1f}%",
        delta=f"{cumplimiento_promedio - 85:.1f}%"
    )

st.divider()

# ============================================
# SECCIÓN 2: GRÁFICOS DE INCIDENTES
# ============================================
st.subheader("🚨 Análisis de Incidentes")

col1, col2 = st.columns(2)

with col1:
    st.write("**Incidentes por Gravedad**")
    if incidentes:
        df_inc = pd.DataFrame(incidentes)
        gravedad_counts = df_inc['gravedad'].value_counts()
        
        fig = go.Figure(data=[go.Bar(
            x=gravedad_counts.index,
            y=gravedad_counts.values,
            marker_color=['#ff4444', '#ff8800', '#ffcc00', '#44ff44'],
            text=gravedad_counts.values,
            textposition='auto'
        )])
        fig.update_layout(
            title="Distribución por Gravedad",
            xaxis_title="Gravedad",
            yaxis_title="Cantidad",
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay incidentes registrados")

with col2:
    st.write("**Incidentes por Área**")
    if incidentes:
        area_counts = df_inc['area'].value_counts()
        
        fig = px.pie(
            values=area_counts.values,
            names=area_counts.index,
            title="Distribución por Área",
            hole=0.4,
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay incidentes registrados")

# Tendencia de incidentes en el tiempo
st.write("**Tendencia de Incidentes (Últimos 30 días)**")
if incidentes:
    df_inc['fecha_ocurrencia'] = pd.to_datetime(df_inc['fecha_ocurrencia']).dt.tz_localize(None)
    fecha_limite = pd.Timestamp.now() - timedelta(days=30)
    df_inc_30d = df_inc[df_inc['fecha_ocurrencia'] >= fecha_limite]
    
    if not df_inc_30d.empty:
        incidentes_por_dia = df_inc_30d.groupby(df_inc_30d['fecha_ocurrencia'].dt.date).size().reset_index()
        incidentes_por_dia.columns = ['Fecha', 'Cantidad']
        
        fig = px.line(
            incidentes_por_dia,
            x='Fecha',
            y='Cantidad',
            markers=True,
            title="Incidentes por Día"
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay incidentes en los últimos 30 días")
else:
    st.info("No hay datos de incidentes")

st.divider()

# ============================================
# SECCIÓN 3: ANÁLISIS DE RIESGOS
# ============================================
st.subheader("⚠️ Matriz de Riesgos")

col1, col2 = st.columns(2)

with col1:
    st.write("**Riesgos por Nivel**")
    if riesgos:
        df_riesgos = pd.DataFrame(riesgos)
        
        # Clasificar riesgos
        nivel_counts = df_riesgos['nivel_riesgo'].value_counts()
        
        colores = []
        for nivel in nivel_counts.index:
            if 'Alto' in nivel or '🔴' in nivel:
                colores.append('#ff4444')
            elif 'Medio' in nivel or '🟡' in nivel:
                colores.append('#ffcc00')
            else:
                colores.append('#44ff44')
        
        fig = go.Figure(data=[go.Bar(
            x=nivel_counts.index,
            y=nivel_counts.values,
            marker_color=colores,
            text=nivel_counts.values,
            textposition='auto'
        )])
        fig.update_layout(
            title="Distribución por Nivel de Riesgo",
            xaxis_title="Nivel",
            yaxis_title="Cantidad",
            height=300
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay riesgos registrados")

with col2:
    st.write("**Riesgos por Área**")
    if riesgos:
        area_riesgos = df_riesgos['area'].value_counts()
        
        fig = px.bar(
            x=area_riesgos.index,
            y=area_riesgos.values,
            title="Riesgos por Área de Trabajo",
            labels={'x': 'Área', 'y': 'Cantidad'},
            color=area_riesgos.values,
            color_continuous_scale='Reds'
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay riesgos registrados")

st.divider()

# ============================================
# SECCIÓN 4: CAPACITACIONES Y EPP
# ============================================
col1, col2 = st.columns(2)

with col1:
    st.subheader("📚 Capacitaciones")
    
    if capacitaciones:
        df_caps = pd.DataFrame(capacitaciones)
        
        # Capacitaciones por estado
        estado_counts = df_caps['estado'].value_counts()
        
        fig = px.pie(
            values=estado_counts.values,
            names=estado_counts.index,
            title="Estado de Capacitaciones",
            color_discrete_map={
                'programada': '#4CAF50',
                'completada': '#2196F3',
                'cancelada': '#f44336'
            }
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Próximas capacitaciones
        st.write("**Próximas Capacitaciones**")
        df_caps['fecha_programada'] = pd.to_datetime(df_caps['fecha_programada']).dt.tz_localize(None)
        fecha_hoy = pd.Timestamp.now()
        proximas = df_caps[df_caps['fecha_programada'] >= fecha_hoy].sort_values('fecha_programada').head(3)
        
        if not proximas.empty:
            for _, cap in proximas.iterrows():
                dias_restantes = (cap['fecha_programada'] - fecha_hoy).days
                st.write(f"🗓️ **{cap['titulo']}** - En {dias_restantes} días")
        else:
            st.info("No hay capacitaciones programadas")
    else:
        st.info("No hay capacitaciones registradas")

with col2:
    st.subheader("🦺 Gestión de EPP")
    
    if epp:
        df_epp = pd.DataFrame(epp)
        
        # EPP por tipo
        tipo_counts = df_epp['tipo'].value_counts().head(5)
        
        fig = px.bar(
            x=tipo_counts.values,
            y=tipo_counts.index,
            orientation='h',
            title="Top 5 Tipos de EPP",
            labels={'x': 'Cantidad', 'y': 'Tipo'},
            color=tipo_counts.values,
            color_continuous_scale='Blues'
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
        
        # Alertas de vencimiento
        st.write("**⚠️ Alertas de Vencimiento**")
        hoy = datetime.now().date()
        alertas = 0
        
        for e in epp:
            if e.get('fecha_vencimiento'):
                fecha_venc = datetime.fromisoformat(e['fecha_vencimiento']).date() if isinstance(e['fecha_vencimiento'], str) else e['fecha_vencimiento']
                dias_restantes = (fecha_venc - hoy).days
                
                if dias_restantes < 0:
                    st.error(f"🔴 {e['nombre']} - Vencido hace {abs(dias_restantes)} días")
                    alertas += 1
                elif dias_restantes <= 7:
                    st.warning(f"🟡 {e['nombre']} - Vence en {dias_restantes} días")
                    alertas += 1
        
        if alertas == 0:
            st.success("✅ Todos los EPP están vigentes")
    else:
        st.info("No hay EPP registrados")

st.divider()

# ============================================
# SECCIÓN 5: INSPECCIONES Y CUMPLIMIENTO
# ============================================
st.subheader("🔍 Inspecciones y Cumplimiento")

col1, col2 = st.columns(2)

with col1:
    st.write("**Nivel de Cumplimiento por Inspección**")
    if inspecciones:
        df_insp = pd.DataFrame(inspecciones)
        df_insp['fecha_inspeccion'] = pd.to_datetime(df_insp['fecha_inspeccion'])
        
        # Últimas 10 inspecciones
        ultimas_insp = df_insp.sort_values('fecha_inspeccion', ascending=False).head(10)
        
        fig = go.Figure(data=[go.Scatter(
            x=ultimas_insp['fecha_inspeccion'],
            y=ultimas_insp['nivel_cumplimiento'],
            mode='lines+markers',
            marker=dict(
                size=10,
                color=ultimas_insp['nivel_cumplimiento'],
                colorscale='RdYlGn',
                showscale=True,
                cmin=0,
                cmax=100
            ),
            line=dict(color='#1f77b4', width=2)
        )])
        
        fig.update_layout(
            title="Evolución del Cumplimiento",
            xaxis_title="Fecha",
            yaxis_title="% Cumplimiento",
            height=300,
            yaxis=dict(range=[0, 100])
        )
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay inspecciones registradas")

with col2:
    st.write("**Inspecciones por Área**")
    if inspecciones:
        area_insp = df_insp['area'].value_counts()
        
        fig = px.pie(
            values=area_insp.values,
            names=area_insp.index,
            title="Distribución de Inspecciones",
            color_discrete_sequence=px.colors.qualitative.Pastel
        )
        fig.update_layout(height=300)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("No hay inspecciones registradas")

st.divider()

# ============================================
# SECCIÓN 6: RESUMEN GENERAL
# ============================================
st.subheader("📋 Resumen General del Sistema")

col1, col2, col3 = st.columns(3)

with col1:
    st.write("**📊 Totales por Módulo**")
    totales = {
        'Incidentes': len(incidentes),
        'Riesgos': len(riesgos),
        'Capacitaciones': len(capacitaciones),
        'EPP': len(epp),
        'Inspecciones': len(inspecciones),
        'Documentos': len(documentos)
    }
    
    for modulo, total in totales.items():
        st.metric(modulo, total)

with col2:
    st.write("**⚡ Acciones Requeridas**")
    
    acciones = 0
    
    # Incidentes abiertos
    if incidentes_abiertos:
        st.warning(f"🚨 {len(incidentes_abiertos)} incidentes abiertos")
        acciones += len(incidentes_abiertos)
    
    # Riesgos altos
    if riesgos_altos:
        st.error(f"⚠️ {len(riesgos_altos)} riesgos altos")
        acciones += len(riesgos_altos)
    
    # EPP vencidos
    if epp_vencidos > 0:
        st.error(f"🦺 {epp_vencidos} EPP vencidos")
        acciones += epp_vencidos
    
    if acciones == 0:
        st.success("✅ No hay acciones pendientes")

with col3:
    st.write("**📈 Indicadores de Salud**")
    
    # Calcular score general
    score = 100
    
    if incidentes_abiertos:
        score -= len(incidentes_abiertos) * 5
    if riesgos_altos:
        score -= len(riesgos_altos) * 10
    if epp_vencidos:
        score -= epp_vencidos * 5
    
    score = max(0, score)
    
    if score >= 80:
        st.success(f"🟢 Excelente: {score}%")
    elif score >= 60:
        st.warning(f"🟡 Bueno: {score}%")
    else:
        st.error(f"🔴 Requiere Atención: {score}%")
    
    st.progress(score / 100)

st.divider()
st.caption(f"Dashboard actualizado en tiempo real | Última actualización: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
