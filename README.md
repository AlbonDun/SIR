# Sistema de Inversión Resiliente (SIR) - Software de Gestión

Software de gestión del Sistema de Inversión Resiliente para Albon.

## Características

### Pestaña 1: Resumen del Estado
- Patrimonio Total y Capital Operativo
- Indicador de Fase (Carga Inicial / Madurez Dinámica)
- Desglose RV/FP/RT con desviaciones vs objetivos
- Alertas de protocolos activos

### Pestaña 2: Centinelas y Protocolos
- Monitorización de indicadores macroeconómicos
- Actualización automática desde fuentes online
- Estado de protocolos tácticos (Estanflación, Alerta Temprana, Oportunidad)

### Pestaña 3: Gestión de Posiciones
- Tabla editable de todas las posiciones
- Separación Capital Operativo / Capital Comprometido
- Actualización automática de precios desde Yahoo Finance
- Añadir/eliminar posiciones

### Pestaña 4: Acciones Requeridas
- DCA mensual sugerido según lógica del SIR
- Distribución automática según protocolo activo
- Seguimiento fiscal (en desarrollo)

## Instalación Local

### 1. Instalar dependencias

```bash
cd sir_app
pip install -r requirements.txt
```

### 2. Ejecutar la aplicación

```bash
python app.py
```

### 3. Abrir en navegador

```
http://localhost:5000
```

## Despliegue Gratuito en Render.com

### 1. Crear cuenta en Render.com (gratuita)

Visita: https://render.com

### 2. Crear nuevo Web Service

- Conecta tu repositorio de GitHub (sube este código primero)
- O usa "Public Git repository" con la URL de tu repo

### 3. Configuración del servicio

```
Name: sir-albon
Environment: Python 3
Build Command: pip install -r requirements.txt
Start Command: gunicorn app:app
```

### 4. Desplegar

- Click en "Create Web Service"
- Render desplegará automáticamente
- Recibirás una URL tipo: https://sir-albon.onrender.com

### Limitación Tier Gratuito

La app "duerme" después de 15 minutos de inactividad. La primera carga tarda ~30 segundos en despertar.

## Estructura de Archivos

```
sir_app/
├── app.py                 # Backend Flask
├── requirements.txt       # Dependencias Python
├── templates/
│   └── index.html        # Frontend (4 pestañas)
├── data/
│   └── sir_data.json     # Base de datos (creada automáticamente)
└── README.md
```

## Uso

### Editar Posiciones

1. Ve a la pestaña "Gestión de Posiciones"
2. Modifica los valores directamente en las celdas
3. Click en "Guardar Cambios"

### Actualizar Precios

1. En "Gestión de Posiciones", click "Actualizar Precios"
2. El sistema consulta Yahoo Finance automáticamente
3. Los precios se actualizan y se guardan

### Actualizar Indicadores

1. Ve a "Centinelas y Protocolos"
2. Modifica los valores manualmente o usa "Actualizar VWCE"
3. Click en "Guardar Cambios"

### Consultar DCA Sugerido

1. Ve a "Acciones Requeridas"
2. El sistema calcula automáticamente según la lógica del SIR
3. Muestra distribución y justificación

## APIs Utilizadas (Gratuitas)

- **Yahoo Finance**: Precios de ETFs y acciones
- **Datos almacenados localmente**: Portfolio del usuario

## Próximas Funcionalidades

- Integración FRED API para indicadores macro
- Seguimiento fiscal completo
- Alertas automáticas por email
- Gráficos históricos de evolución
- Exportación de reportes PDF

## Soporte

Desarrollado por el Guardián Algorítmico para Albon.
