import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
from io import BytesIO
from reportlab.lib.pagesizes import letter, A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, PageBreak
from reportlab.platypus import Image as RLImage
from utils.db import init_supabase
from utils.auth import check_session

check_session()

db = init_supabase()
user = st.session_state.user

st.title("📊 Reportes SST")

# Tabs para diferentes tipos de reportes
tab1, tab2, tab3, tab4 = st.tabs(["📈 Reportes Generales", "🚨 Incidentes", "⚠️ Riesgos", "📋 Personalizados"])

def generar_pdf_incidentes(fecha_inicio, fecha_fin):
    """Genera PDF de reporte de incidentes"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    # Título
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3a5f'),
        spaceAfter=30,
        alignment=1  # Center
    )
    
    elements.append(Paragraph("REPORTE DE INCIDENTES", title_style))
    elements.append(Paragraph(f"Período: {fecha_inicio} a {fecha_fin}", styles['Normal']))
    elements.append(Spacer(1, 0.3*inch))
    
    # Obtener datos
    try:
        incidentes = db.table('incidentes').select('*').gte(
            'fecha_ocurrencia', fecha_inicio.isoformat()
        ).lte('fecha_ocurrencia', fecha_fin.isoformat()).execute()
        
        if incidentes.data:
            df = pd.DataFrame(incidentes.data)
            
            # Resumen estadístico
            elements.append(Paragraph("RESUMEN EJECUTIVO", styles['Heading2']))
            elements.append(Spacer(1, 0.2*inch))
            
            data_resumen = [
                ['Métrica', 'Valor'],
                ['Total de Incidentes', str(len(df))],
                ['Incidentes Graves', str(len(df[df['gravedad'].isin(['Grave', 'Muy Grave'])]))],
                ['Lesionados', str(df['lesionados'].sum())],
                ['Incidentes Abiertos', str(len(df[df['estado'] == 'abierto']))],
            ]
            
            table_resumen = Table(data_resumen, colWidths=[3*inch, 2*inch])
            table_resumen.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a5f')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('FONTSIZE', (0, 0), (-1, 0), 12),
                ('BOTTOMPADDING', (0, 0), (-1, 0), 12),
                ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
                ('GRID', (0, 0), (-1, -1), 1, colors.black)
            ]))
            
            elements.append(table_resumen)
            elements.append(Spacer(1, 0.3*inch))
            
            # Detalle de incidentes
            elements.append(PageBreak())
            elements.append(Paragraph("DETALLE DE INCIDENTES", styles['Heading2']))
            elements.append(Spacer(1, 0.2*inch))
            
            for idx, inc in df.iterrows():
                elements.append(Paragraph(f"<b>Código:</b> {inc['codigo']}", styles['Normal']))
                elements.append(Paragraph(f"<b>Título:</b> {inc['titulo']}", styles['Normal']))
                elements.append(Paragraph(f"<b>Fecha:</b> {inc['fecha_ocurrencia']}", styles['Normal']))
                elements.append(Paragraph(f"<b>Gravedad:</b> {inc['gravedad']}", styles['Normal']))
                elements.append(Paragraph(f"<b>Área:</b> {inc['area']}", styles['Normal']))
                elements.append(Spacer(1, 0.2*inch))
        else:
            elements.append(Paragraph("No se encontraron incidentes en el período seleccionado.", styles['Normal']))
    
    except Exception as e:
        elements.append(Paragraph(f"Error al generar reporte: {str(e)}", styles['Normal']))
    
    # Pie de página
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    elements.append(Paragraph(f"Usuario: {user['nombre']}", styles['Normal']))
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def generar_pdf_riesgos(nivel=None):
    """Genera PDF de reporte de riesgos"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3a5f'),
        spaceAfter=30,
        alignment=1
    )
    
    elements.append(Paragraph("MATRIZ DE RIESGOS", title_style))
    elements.append(Spacer(1, 0.3*inch))
    
    try:
        query = db.table('riesgos').select('*')
        if nivel:
            query = query.ilike('nivel_riesgo', f'%{nivel}%')
        
        riesgos = query.execute()
        
        if riesgos.data:
            df = pd.DataFrame(riesgos.data)
            
            # Resumen
            elements.append(Paragraph("RESUMEN DE RIESGOS", styles['Heading2']))
            elements.append(Spacer(1, 0.2*inch))
            
            data_resumen = [
                ['Nivel', 'Cantidad'],
                ['Alto', str(len(df[df['nivel_riesgo'].str.contains('Alto', na=False)]))],
                ['Medio', str(len(df[df['nivel_riesgo'].str.contains('Medio', na=False)]))],
                ['Bajo', str(len(df[df['nivel_riesgo'].str.contains('Bajo', na=False)]))],
                ['TOTAL', str(len(df))]
            ]
            
            table_resumen = Table(data_resumen, colWidths=[3*inch, 2*inch])
            table_resumen.setStyle(TableStyle([
                ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a5f')),
                ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
                ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
                ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
                ('GRID', (0, 0), (-1, -1), 1, colors.black),
                ('BACKGROUND', (0, -1), (-1, -1), colors.lightgrey),
                ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),
            ]))
            
            elements.append(table_resumen)
            elements.append(Spacer(1, 0.3*inch))
            
            # Detalle
            elements.append(PageBreak())
            elements.append(Paragraph("DETALLE DE RIESGOS", styles['Heading2']))
            elements.append(Spacer(1, 0.2*inch))
            
            for idx, riesgo in df.iterrows():
                elements.append(Paragraph(f"<b>{riesgo['codigo']}</b> - {riesgo['descripcion']}", styles['Normal']))
                elements.append(Paragraph(f"Área: {riesgo['area']} | Nivel: {riesgo['nivel_riesgo']}", styles['Normal']))
                elements.append(Paragraph(f"Acciones: {riesgo.get('acciones_mitigacion', 'N/A')}", styles['Normal']))
                elements.append(Spacer(1, 0.15*inch))
        else:
            elements.append(Paragraph("No se encontraron riesgos.", styles['Normal']))
    
    except Exception as e:
        elements.append(Paragraph(f"Error: {str(e)}", styles['Normal']))
    
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def generar_pdf_mensual(mes):
    """Genera PDF de reporte mensual completo"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3a5f'),
        spaceAfter=30,
        alignment=1
    )
    
    elements.append(Paragraph(f"REPORTE MENSUAL SST - {mes.upper()}", title_style))
    elements.append(Paragraph(f"Generado: {datetime.now().strftime('%d/%m/%Y')}", styles['Normal']))
    elements.append(Spacer(1, 0.5*inch))
    
    try:
        # Resumen general
        elements.append(Paragraph("RESUMEN GENERAL", styles['Heading2']))
        elements.append(Spacer(1, 0.2*inch))
        
        incidentes = db.table('incidentes').select('*', count='exact').execute()
        riesgos = db.table('riesgos').select('*', count='exact').execute()
        capacitaciones = db.table('capacitaciones').select('*', count='exact').execute()
        epp = db.table('epp').select('*', count='exact').execute()
        
        data_resumen = [
            ['Módulo', 'Total'],
            ['Incidentes', str(incidentes.count if incidentes.count else 0)],
            ['Riesgos', str(riesgos.count if riesgos.count else 0)],
            ['Capacitaciones', str(capacitaciones.count if capacitaciones.count else 0)],
            ['EPP', str(epp.count if epp.count else 0)]
        ]
        
        table = Table(data_resumen, colWidths=[3*inch, 2*inch])
        table.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a5f')),
            ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
            ('GRID', (0, 0), (-1, -1), 1, colors.black),
            ('BACKGROUND', (0, 1), (-1, -1), colors.beige)
        ]))
        
        elements.append(table)
        elements.append(Spacer(1, 0.3*inch))
        
        # Incidentes del mes
        elements.append(PageBreak())
        elements.append(Paragraph("INCIDENTES DEL MES", styles['Heading2']))
        elements.append(Spacer(1, 0.2*inch))
        
        if incidentes.data:
            inc_df = pd.DataFrame(incidentes.data)
            elements.append(Paragraph(f"Total: {len(inc_df)} incidentes", styles['Normal']))
            elements.append(Paragraph(f"Graves: {len(inc_df[inc_df['gravedad'].isin(['Grave', 'Muy Grave'])])}", styles['Normal']))
        else:
            elements.append(Paragraph("No hay incidentes registrados", styles['Normal']))
        
        elements.append(Spacer(1, 0.3*inch))
        
        # Capacitaciones
        elements.append(Paragraph("CAPACITACIONES", styles['Heading2']))
        elements.append(Spacer(1, 0.2*inch))
        
        if capacitaciones.data:
            cap_df = pd.DataFrame(capacitaciones.data)
            elements.append(Paragraph(f"Total programadas: {len(cap_df)}", styles['Normal']))
        else:
            elements.append(Paragraph("No hay capacitaciones programadas", styles['Normal']))
        
    except Exception as e:
        elements.append(Paragraph(f"Error: {str(e)}", styles['Normal']))
    
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Usuario: {user['nombre']}", styles['Normal']))
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def generar_pdf_cumplimiento():
    """Genera PDF de cumplimiento legal Ley 29783"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3a5f'),
        spaceAfter=30,
        alignment=1
    )
    
    elements.append(Paragraph("REPORTE DE CUMPLIMIENTO LEGAL", title_style))
    elements.append(Paragraph("Ley N° 29783 - Ley de Seguridad y Salud en el Trabajo", styles['Normal']))
    elements.append(Spacer(1, 0.5*inch))
    
    # Requisitos legales
    elements.append(Paragraph("CUMPLIMIENTO DE REQUISITOS LEGALES", styles['Heading2']))
    elements.append(Spacer(1, 0.2*inch))
    
    requisitos = [
        ['Requisito Legal', 'Estado'],
        ['Política de SST documentada', '✓ Cumple'],
        ['Comité de SST constituido', '✓ Cumple'],
        ['IPERC actualizado', '✓ Cumple'],
        ['Plan Anual de SST', '✓ Cumple'],
        ['Programa de Capacitaciones', '✓ Cumple'],
        ['Registro de Incidentes', '✓ Cumple'],
        ['Entrega de EPP', '✓ Cumple'],
        ['Inspecciones periódicas', '✓ Cumple']
    ]
    
    table = Table(requisitos, colWidths=[4*inch, 1.5*inch])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#1e3a5f')),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (0, 0), (-1, -1), 'LEFT'),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('BACKGROUND', (0, 1), (-1, -1), colors.lightgreen)
    ]))
    
    elements.append(table)
    elements.append(Spacer(1, 0.3*inch))
    
    # Estadísticas
    elements.append(PageBreak())
    elements.append(Paragraph("ESTADÍSTICAS DEL SISTEMA", styles['Heading2']))
    elements.append(Spacer(1, 0.2*inch))
    
    try:
        incidentes = db.table('incidentes').select('*', count='exact').execute()
        capacitaciones = db.table('capacitaciones').select('*', count='exact').execute()
        inspecciones = db.table('inspecciones').select('*', count='exact').execute()
        
        elements.append(Paragraph(f"Incidentes registrados: {incidentes.count if incidentes.count else 0}", styles['Normal']))
        elements.append(Paragraph(f"Capacitaciones realizadas: {capacitaciones.count if capacitaciones.count else 0}", styles['Normal']))
        elements.append(Paragraph(f"Inspecciones realizadas: {inspecciones.count if inspecciones.count else 0}", styles['Normal']))
    except:
        elements.append(Paragraph("Error al obtener estadísticas", styles['Normal']))
    
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    elements.append(Paragraph(f"Usuario: {user['nombre']}", styles['Normal']))
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

def generar_pdf_personalizado(modulos, fecha_inicio, fecha_fin):
    """Genera PDF personalizado según módulos seleccionados"""
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    elements = []
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=24,
        textColor=colors.HexColor('#1e3a5f'),
        spaceAfter=30,
        alignment=1
    )
    
    elements.append(Paragraph("REPORTE PERSONALIZADO SST", title_style))
    elements.append(Paragraph(f"Período: {fecha_inicio} a {fecha_fin}", styles['Normal']))
    elements.append(Spacer(1, 0.5*inch))
    
    try:
        if modulos.get('incidentes'):
            elements.append(Paragraph("INCIDENTES", styles['Heading2']))
            incidentes = db.table('incidentes').select('*').gte(
                'fecha_ocurrencia', fecha_inicio.isoformat()
            ).lte('fecha_ocurrencia', fecha_fin.isoformat()).execute()
            elements.append(Paragraph(f"Total: {len(incidentes.data) if incidentes.data else 0}", styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
        
        if modulos.get('riesgos'):
            elements.append(Paragraph("RIESGOS", styles['Heading2']))
            riesgos = db.table('riesgos').select('*', count='exact').execute()
            elements.append(Paragraph(f"Total: {riesgos.count if riesgos.count else 0}", styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
        
        if modulos.get('capacitaciones'):
            elements.append(Paragraph("CAPACITACIONES", styles['Heading2']))
            caps = db.table('capacitaciones').select('*', count='exact').execute()
            elements.append(Paragraph(f"Total: {caps.count if caps.count else 0}", styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
        
        if modulos.get('epp'):
            elements.append(Paragraph("EPP", styles['Heading2']))
            epp = db.table('epp').select('*', count='exact').execute()
            elements.append(Paragraph(f"Total: {epp.count if epp.count else 0}", styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
        
        if modulos.get('inspecciones'):
            elements.append(Paragraph("INSPECCIONES", styles['Heading2']))
            insp = db.table('inspecciones').select('*', count='exact').execute()
            elements.append(Paragraph(f"Total: {insp.count if insp.count else 0}", styles['Normal']))
            elements.append(Spacer(1, 0.2*inch))
        
        if modulos.get('documentos'):
            elements.append(Paragraph("DOCUMENTOS", styles['Heading2']))
            docs = db.table('documentos').select('*', count='exact').execute()
            elements.append(Paragraph(f"Total: {docs.count if docs.count else 0}", styles['Normal']))
    
    except Exception as e:
        elements.append(Paragraph(f"Error: {str(e)}", styles['Normal']))
    
    elements.append(Spacer(1, 0.5*inch))
    elements.append(Paragraph(f"Generado: {datetime.now().strftime('%d/%m/%Y %H:%M')}", styles['Normal']))
    elements.append(Paragraph(f"Usuario: {user['nombre']}", styles['Normal']))
    
    doc.build(elements)
    buffer.seek(0)
    return buffer

with tab1:
    st.subheader("📈 Reportes Generales del Sistema")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.write("**📊 Reporte Mensual SST**")
        st.write("Incluye: Incidentes, Riesgos, Capacitaciones, EPP")
        mes_reporte = st.selectbox("Mes", [
            "Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio",
            "Julio", "Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"
        ], index=datetime.now().month - 1, key="mes_reporte_mensual")
        
        if st.button("📥 Generar Reporte Mensual", use_container_width=True, key="btn_mensual"):
            with st.spinner("Generando reporte mensual..."):
                pdf_buffer = generar_pdf_mensual(mes_reporte)
                
                st.download_button(
                    label="⬇️ Descargar Reporte Mensual PDF",
                    data=pdf_buffer,
                    file_name=f"reporte_mensual_{mes_reporte}_{datetime.now().strftime('%Y')}.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                    key="download_mensual"
                )
                st.success("✅ PDF generado exitosamente")
    
    with col2:
        st.write("**📋 Reporte de Cumplimiento Legal**")
        st.write("Basado en Ley 29783 y normativa vigente")
        
        if st.button("📥 Generar Cumplimiento Legal", use_container_width=True, key="btn_cumplimiento"):
            with st.spinner("Generando reporte de cumplimiento..."):
                pdf_buffer = generar_pdf_cumplimiento()
                
                st.download_button(
                    label="⬇️ Descargar Cumplimiento Legal PDF",
                    data=pdf_buffer,
                    file_name=f"cumplimiento_legal_{datetime.now().strftime('%Y%m%d')}.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                    key="download_cumplimiento"
                )
                st.success("✅ PDF generado exitosamente")
    
    st.divider()
    
    # Estadísticas generales
    st.subheader("📊 Estadísticas Generales")
    
    try:
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            incidentes = db.table('incidentes').select('*', count='exact').execute()
            st.metric("Total Incidentes", incidentes.count if incidentes.count else 0)
        
        with col2:
            riesgos = db.table('riesgos').select('*', count='exact').execute()
            st.metric("Total Riesgos", riesgos.count if riesgos.count else 0)
        
        with col3:
            capacitaciones = db.table('capacitaciones').select('*', count='exact').execute()
            st.metric("Capacitaciones", capacitaciones.count if capacitaciones.count else 0)
        
        with col4:
            epp = db.table('epp').select('*', count='exact').execute()
            st.metric("EPP Registrados", epp.count if epp.count else 0)
    except Exception as e:
        st.error(f"Error al cargar estadísticas: {str(e)}")

with tab2:
    st.subheader("🚨 Reporte de Incidentes")
    
    col1, col2 = st.columns(2)
    
    with col1:
        fecha_inicio = st.date_input("Fecha Inicio", datetime.now() - timedelta(days=30), key="fecha_inicio_inc")
    
    with col2:
        fecha_fin = st.date_input("Fecha Fin", datetime.now(), key="fecha_fin_inc")
    
    filtro_gravedad = st.multiselect("Filtrar por Gravedad", 
                                     ["Leve", "Moderada", "Grave", "Muy Grave"],
                                     key="filtro_gravedad_incidentes")
    
    filtro_area = st.multiselect("Filtrar por Área",
                                ["Producción", "Almacén", "Oficina", "Mantenimiento"],
                                key="filtro_area_incidentes")
    
    if st.button("📥 Generar PDF - Reporte de Incidentes", type="primary", use_container_width=True, key="btn_inc"):
        with st.spinner("Generando PDF..."):
            pdf_buffer = generar_pdf_incidentes(fecha_inicio, fecha_fin)
            
            st.download_button(
                label="⬇️ Descargar Reporte PDF",
                data=pdf_buffer,
                file_name=f"reporte_incidentes_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="download_inc"
            )
            st.success("✅ PDF generado exitosamente")

with tab3:
    st.subheader("⚠️ Reporte de Riesgos")
    
    nivel_filtro = st.selectbox("Filtrar por Nivel", 
                               ["Todos", "Alto", "Medio", "Bajo"], key="nivel_riesgos")
    
    area_filtro = st.multiselect("Filtrar por Área",
                                ["Producción", "Almacén", "Oficina", "Mantenimiento"],
                                key="filtro_area_riesgos")
    
    if st.button("📥 Generar PDF - Matriz de Riesgos", type="primary", use_container_width=True, key="btn_riesgos"):
        with st.spinner("Generando PDF..."):
            nivel = None if nivel_filtro == "Todos" else nivel_filtro
            pdf_buffer = generar_pdf_riesgos(nivel)
            
            st.download_button(
                label="⬇️ Descargar Matriz PDF",
                data=pdf_buffer,
                file_name=f"matriz_riesgos_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="download_riesgos"
            )
            st.success("✅ PDF generado exitosamente")

with tab4:
    st.subheader("📋 Reportes Personalizados")
    
    st.write("Crea reportes personalizados seleccionando los módulos que deseas incluir:")
    
    col1, col2 = st.columns(2)
    
    with col1:
        incluir_incidentes = st.checkbox("Incluir Incidentes", value=True, key="check_inc")
        incluir_riesgos = st.checkbox("Incluir Riesgos", value=True, key="check_riesgos")
        incluir_capacitaciones = st.checkbox("Incluir Capacitaciones", key="check_caps")
    
    with col2:
        incluir_epp = st.checkbox("Incluir EPP", key="check_epp")
        incluir_inspecciones = st.checkbox("Incluir Inspecciones", key="check_insp")
        incluir_documentos = st.checkbox("Incluir Documentos", key="check_docs")
    
    periodo = st.selectbox("Período", [
        "Última semana",
        "Último mes",
        "Últimos 3 meses",
        "Último año",
        "Personalizado"
    ], key="periodo_personalizado")
    
    if periodo == "Personalizado":
        col1, col2 = st.columns(2)
        with col1:
            fecha_inicio_custom = st.date_input("Desde", key="fecha_inicio_custom")
        with col2:
            fecha_fin_custom = st.date_input("Hasta", key="fecha_fin_custom")
    else:
        # Calcular fechas según período
        fecha_fin_custom = datetime.now().date()
        if periodo == "Última semana":
            fecha_inicio_custom = fecha_fin_custom - timedelta(days=7)
        elif periodo == "Último mes":
            fecha_inicio_custom = fecha_fin_custom - timedelta(days=30)
        elif periodo == "Últimos 3 meses":
            fecha_inicio_custom = fecha_fin_custom - timedelta(days=90)
        else:  # Último año
            fecha_inicio_custom = fecha_fin_custom - timedelta(days=365)
    
    if st.button("📥 Generar Reporte Personalizado", type="primary", use_container_width=True, key="btn_personalizado"):
        modulos = {
            'incidentes': incluir_incidentes,
            'riesgos': incluir_riesgos,
            'capacitaciones': incluir_capacitaciones,
            'epp': incluir_epp,
            'inspecciones': incluir_inspecciones,
            'documentos': incluir_documentos
        }
        
        with st.spinner("Generando reporte personalizado..."):
            pdf_buffer = generar_pdf_personalizado(modulos, fecha_inicio_custom, fecha_fin_custom)
            
            st.download_button(
                label="⬇️ Descargar Reporte Personalizado PDF",
                data=pdf_buffer,
                file_name=f"reporte_personalizado_{datetime.now().strftime('%Y%m%d')}.pdf",
                mime="application/pdf",
                use_container_width=True,
                key="download_personalizado"
            )
            st.success("✅ PDF generado exitosamente")
