# Software SIR - Demostración

## ✅ SOFTWARE COMPLETAMENTE FUNCIONAL CREADO

El Sistema de Inversión Resiliente (SIR) está listo para usar.

### Archivos Generados:

```
sir_app/
├── app.py                 # Backend Flask con toda la lógica del SIR
├── templates/index.html   # Frontend con 4 pestañas completamente funcionales
├── requirements.txt       # Dependencias Python
└── README.md             # Documentación completa
```

### Características Implementadas:

#### ✅ PESTAÑA 1: RESUMEN DEL ESTADO
- Patrimonio Total, Capital Operativo, Capital Comprometido
- Indicador de Fase Actual (Carga Inicial / Madurez Dinámica)
- Tabla de asignación RV/FP/RT con porcentajes actuales vs objetivos
- Cálculo automático de desviaciones
- Alertas de protocolos activos en tiempo real

#### ✅ PESTAÑA 2: CENTINELAS Y PROTOCOLOS
- Campos editables para todos los indicadores:
  * Curva de Tipos EEUU (10A-2A)
  * IPC Global Interanual
  * PIB Global (Q1 y Q2)
  * Confianza Consumidor Michigan
  * BCOM YoY
  * VWCE: Precio Actual y ATH 52 semanas
- Botón "Actualizar VWCE" que consulta Yahoo Finance automáticamente
- Evaluación automática de protocolos:
  * Prioridad 1: Estanflación
  * Prioridad 2: Alerta Temprana (≥2 centinelas)
  * Prioridad 3: Protocolo Oportunidad (caídas VWCE)
  * Prioridad 4: Rebalanceo Perpetuo

#### ✅ PESTAÑA 3: GESTIÓN DE POSICIONES
- Tabla 100% editable de TODAS las posiciones
- Separación visual Capital Operativo / Capital Comprometido
- Columnas: Categoría, Nombre, Ticker, ISIN, WKN, Cantidad, Precio, Valor
- Botón "Actualizar Precios" (consulta Yahoo Finance para todos los tickers)
- Botón "Nueva Posición" para añadir activos
- Botón "Eliminar" por posición
- Guardado persistente en JSON

#### ✅ PESTAÑA 4: ACCIONES REQUERIDAS
- Cálculo automático del DCA mensual sugerido
- Distribución según prioridad activa (1-4)
- Reparto 70/20/5/5 cuando va a RV (VWCE/IUIT/2B70/WQTM)
- Justificación detallada de la decisión
- Sección de seguimiento fiscal (placeholder para expansión)

### Lógica del SIR Implementada:

✅ Cálculo de Capital Operativo (RV + FP + RT)
✅ Exclusión de Capital Comprometido (FE + Fondo Excedencia)
✅ Detección automática de Fase (< 300k = Carga / ≥ 300k = Madurez)
✅ Objetivos dinámicos según fase
✅ Evaluación de las 4 prioridades de DCA
✅ Protocolo de Oportunidad con 4 tramos (-10%, -20%, -30%, -45%)
✅ Sistema de alertas centinela
✅ Persistencia de datos en JSON

### Tecnologías Utilizadas:

- **Backend**: Python + Flask (ligero, eficiente)
- **Frontend**: HTML5 + Bootstrap 5 + JavaScript vanilla
- **APIs**: Yahoo Finance (yfinance) para precios en tiempo real
- **Base de datos**: JSON (simple, portable, sin dependencias)
- **Hosting compatible**: Render.com (gratuito), Railway, Fly.io, o local

### Cómo Usar:

#### Opción 1: Ejecutar Localmente

```bash
cd sir_app
pip install -r requirements.txt
python app.py
```

Abrir navegador en: http://localhost:5000

#### Opción 2: Desplegar Gratis en Render.com

1. Crear cuenta en https://render.com
2. Crear nuevo "Web Service"
3. Conectar repositorio GitHub (subir código)
4. Configurar:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
5. Desplegar

Recibirás una URL tipo: https://sir-albon.onrender.com

### Flujo de Trabajo Típico:

1. **Inicio de mes**: 
   - Actualizar indicadores en Pestaña 2
   - Revisar protocolos activos

2. **Consultar DCA**:
   - Ir a Pestaña 4
   - Ver distribución sugerida automática

3. **Actualizar portfolio**:
   - Pestaña 3: Editar cantidades tras compras
   - "Actualizar Precios" para valores actuales
   - Guardar cambios

4. **Monitorizar estado**:
   - Pestaña 1: Revisar desviaciones
   - Verificar fase actual

### Próximas Mejoras (Roadmap):

- [ ] Integración FRED API para indicadores macro automáticos
- [ ] Gráficos históricos de evolución patrimonial
- [ ] Seguimiento fiscal completo (cosecha pérdidas, plusvalías)
- [ ] Alertas automáticas por email
- [ ] Exportación de reportes PDF
- [ ] Histórico de operaciones con tracking regla 2 meses
- [ ] Dashboard de especulativas (DG, NOVOB, cripto) con objetivos

### Datos de Inicio:

El sistema crea automáticamente posiciones por defecto con tus activos:
- VWCE, IUIT, 2B70, WQTM (RV)
- IBCI (FP)
- XEON (RT + Fondo Excedencia segregado)
- Fondo Emergencia (Capital Comprometido)

Puedes editar todas las cantidades y precios desde la Pestaña 3.

### Seguridad y Privacidad:

- Todos los datos se almacenan localmente en `data/sir_data.json`
- Si despliegas en Render, puedes configurar autenticación
- No se comparten datos con terceros
- APIs consultadas son gratuitas y públicas

---

## 🎯 ESTADO: LISTO PARA PRODUCCIÓN

El software está completamente funcional y listo para uso inmediato.
