from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime
import yfinance as yf

app = Flask(__name__)

# Ruta del archivo de datos
DATA_FILE = 'data/sir_data.json'

def load_data():
    """Carga los datos desde el archivo JSON"""
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    return get_default_data()

def save_data(data):
    """Guarda los datos en el archivo JSON"""
    os.makedirs('data', exist_ok=True)
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)

def get_default_data():
    """Estructura de datos por defecto"""
    return {
        'positions': [
            {
                'id': 1,
                'categoria': 'Núcleo',
                'nombre': 'Vanguard FTSE All-World',
                'ticker': 'VWCE.DE',
                'isin': 'IE00BK5BQT80',
                'wkn': 'A2PKXG',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': True
            },
            {
                'id': 2,
                'categoria': 'Satélite Principal',
                'nombre': 'iShares MSCI World Information Technology',
                'ticker': 'IUIT.L',
                'isin': 'IE00BJ5JNZ06',
                'wkn': 'A2PJJL',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': True
            },
            {
                'id': 3,
                'categoria': 'Satélite Temático 1',
                'nombre': 'Lyxor MSCI Disruptive Technology',
                'ticker': '2B70.DE',
                'isin': 'LU2023678282',
                'wkn': 'LYX0ZG',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': True
            },
            {
                'id': 4,
                'categoria': 'Satélite Temático 2',
                'nombre': 'WisdomTree Quality Dividend Growth',
                'ticker': 'WQTM.L',
                'isin': 'IE00BZ56RG20',
                'wkn': 'A2AG1D',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': True
            },
            {
                'id': 5,
                'categoria': 'Fondo Permanencia',
                'nombre': 'iShares EUR Inflation Linked Gov Bond',
                'ticker': 'IBCI.L',
                'isin': 'IE00B0M62S72',
                'wkn': 'A0HG2S',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': True
            },
            {
                'id': 6,
                'categoria': 'Reserva Táctica',
                'nombre': 'Xtrackers II EUR Overnight Rate Swap',
                'ticker': 'XEON.DE',
                'isin': 'LU0290358497',
                'wkn': 'DBX0AN',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': True
            },
            {
                'id': 7,
                'categoria': 'Capital Comprometido',
                'nombre': 'Fondo Excedencia (parte de XEON)',
                'ticker': 'XEON.DE',
                'isin': 'LU0290358497',
                'wkn': 'DBX0AN',
                'cantidad': 0,
                'precio_actual': 0,
                'operativo': False,
                'valor_fijo': 15000
            },
            {
                'id': 8,
                'categoria': 'Capital Comprometido',
                'nombre': 'Fondo Emergencia',
                'ticker': 'CASH',
                'isin': 'N/A',
                'wkn': 'N/A',
                'cantidad': 0,
                'precio_actual': 1,
                'operativo': False,
                'valor_fijo': 4200
            }
        ],
        'indicators': {
            'curva_tipos': 0.0,
            'ipc_global': 0.0,
            'pib_q1': 0.0,
            'pib_q2': 0.0,
            'confianza_consumidor': 0.0,
            'bcom_yoy': 0.0,
            'vwce_actual': 0.0,
            'vwce_ath_52w': 0.0,
            'ultima_actualizacion': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        },
        'dca_mensual': 1000,
        'objetivo_rt_carga': 12500,
        'umbral_fase_madurez': 300000
    }

def calcular_metricas(data):
    """Calcula todas las métricas del SIR"""
    positions = data['positions']
    indicators = data['indicators']
    
    # Calcular valores de posiciones
    rv_total = 0
    fp_total = 0
    rt_operativa = 0
    capital_comprometido = 0
    
    for pos in positions:
        if 'valor_fijo' in pos:
            valor = pos['valor_fijo']
        else:
            valor = pos['cantidad'] * pos['precio_actual']
        
        if not pos['operativo']:
            capital_comprometido += valor
        elif pos['categoria'] in ['Núcleo', 'Satélite Principal', 'Satélite Temático 1', 'Satélite Temático 2', 'Especulativa']:
            rv_total += valor
        elif pos['categoria'] == 'Fondo Permanencia':
            fp_total += valor
        elif pos['categoria'] == 'Reserva Táctica':
            rt_operativa += valor
    
    capital_operativo = rv_total + fp_total + rt_operativa
    patrimonio_total = capital_operativo + capital_comprometido
    
    # Determinar fase
    if capital_operativo >= data['umbral_fase_madurez']:
        fase = 'Madurez Dinámica'
        objetivos = {'RV': 60, 'FP': 30, 'RT': 10}
    else:
        fase = 'Carga Inicial'
        objetivos = {'RV': 67, 'FP': 33, 'RT': 0}  # RT segregada
    
    # Calcular porcentajes actuales
    if capital_operativo > 0:
        rv_pct = (rv_total / capital_operativo) * 100
        fp_pct = (fp_total / capital_operativo) * 100
        rt_pct = (rt_operativa / capital_operativo) * 100
    else:
        rv_pct = fp_pct = rt_pct = 0
    
    # Calcular desviaciones
    desviaciones = {
        'RV': rv_pct - objetivos['RV'],
        'FP': fp_pct - objetivos['FP'],
        'RT': rt_pct - objetivos['RT'] if fase == 'Madurez Dinámica' else 0
    }
    
    # Evaluar protocolos
    protocolos_activos = evaluar_protocolos(indicators, data)
    
    return {
        'patrimonio_total': patrimonio_total,
        'capital_operativo': capital_operativo,
        'capital_comprometido': capital_comprometido,
        'rv_total': rv_total,
        'fp_total': fp_total,
        'rt_operativa': rt_operativa,
        'rv_pct': rv_pct,
        'fp_pct': fp_pct,
        'rt_pct': rt_pct,
        'fase': fase,
        'objetivos': objetivos,
        'desviaciones': desviaciones,
        'protocolos_activos': protocolos_activos
    }

def evaluar_protocolos(indicators, data):
    """Evalúa qué protocolos están activos"""
    protocolos = []
    
    # Protocolo 1: Estanflación
    if indicators['ipc_global'] > 5 and indicators['pib_q1'] < 0 and indicators['pib_q2'] < 0:
        protocolos.append({
            'nombre': 'MODO DEFENSA: ESTANFLACIÓN',
            'prioridad': 1,
            'accion': '100% DCA a rebalanceo hacia 50% RV / 30% FP / 20% ORO'
        })
    
    # Protocolo 2: Alerta Temprana
    condiciones_centinela = 0
    if indicators['curva_tipos'] < 0.1:
        condiciones_centinela += 1
    if indicators['bcom_yoy'] > 15:
        condiciones_centinela += 1
    if indicators['confianza_consumidor'] < 65:
        condiciones_centinela += 1
    
    if condiciones_centinela >= 2:
        protocolos.append({
            'nombre': 'ESTADO ALERTA TEMPRANA',
            'prioridad': 2,
            'accion': 'DCA 50% RV / 50% FP'
        })
    
    # Protocolo 3: Oportunidad (basado en caída VWCE)
    if indicators['vwce_ath_52w'] > 0:
        caida_pct = ((indicators['vwce_actual'] - indicators['vwce_ath_52w']) / indicators['vwce_ath_52w']) * 100
        
        if caida_pct <= -45:
            protocolos.append({
                'nombre': 'PROTOCOLO OPORTUNIDAD: Tramo 4',
                'prioridad': 3,
                'accion': 'Desplegar 20% RT (último tramo)',
                'caida': caida_pct
            })
        elif caida_pct <= -30:
            protocolos.append({
                'nombre': 'PROTOCOLO OPORTUNIDAD: Tramo 3',
                'prioridad': 3,
                'accion': 'Desplegar 30% RT',
                'caida': caida_pct
            })
        elif caida_pct <= -20:
            protocolos.append({
                'nombre': 'PROTOCOLO OPORTUNIDAD: Tramo 2',
                'prioridad': 3,
                'accion': 'Desplegar 30% RT',
                'caida': caida_pct
            })
        elif caida_pct <= -10:
            protocolos.append({
                'nombre': 'PROTOCOLO OPORTUNIDAD: Tramo 1',
                'prioridad': 3,
                'accion': 'Desplegar 20% RT',
                'caida': caida_pct
            })
    
    return protocolos

def calcular_dca_sugerido(metricas, data):
    """Calcula la distribución sugerida del DCA mensual"""
    dca = data['dca_mensual']
    protocolos = metricas['protocolos_activos']
    
    # Prioridad 1: Estanflación
    if any(p['prioridad'] == 1 for p in protocolos):
        return {
            'distribucion': 'Rebalanceo hacia objetivo temporal',
            'detalle': {
                'RV (50%)': dca * 0.5,
                'FP (30%)': dca * 0.3,
                'ORO (20%)': dca * 0.2
            },
            'justificacion': 'MODO DEFENSA: ESTANFLACIÓN activo'
        }
    
    # Prioridad 2: Alerta Temprana
    if any(p['prioridad'] == 2 for p in protocolos):
        return {
            'distribucion': '50% RV / 50% FP',
            'detalle': {
                'RV': dca * 0.5,
                'FP': dca * 0.5
            },
            'justificacion': 'ESTADO ALERTA TEMPRANA activo (≥2 centinelas)'
        }
    
    # Prioridad 3: Protocolo Oportunidad (despliegue RT)
    if any(p['prioridad'] == 3 for p in protocolos):
        return {
            'distribucion': 'Despliegue de Reserva Táctica',
            'detalle': protocolos[0]['accion'],
            'justificacion': f'PROTOCOLO OPORTUNIDAD: {protocolos[0]["nombre"]}'
        }
    
    # Prioridad 4: Rebalanceo Perpetuo
    desv = metricas['desviaciones']
    
    # Identificar componente más infraponderado
    if desv['RV'] <= desv['FP'] and desv['RV'] <= desv.get('RT', 0):
        componente = 'RV'
        detalle = {
            'VWCE (70%)': dca * 0.70,
            'IUIT (20%)': dca * 0.20,
            '2B70 (5%)': dca * 0.05,
            'WQTM (5%)': dca * 0.05
        }
    elif desv['FP'] <= desv['RV'] and desv['FP'] <= desv.get('RT', 0):
        componente = 'FP'
        detalle = {
            'IBCI (100%)': dca
        }
    else:
        componente = 'RT'
        detalle = {
            'XEON (100%)': dca
        }
    
    return {
        'distribucion': f'100% a {componente} (más infraponderado)',
        'detalle': detalle,
        'justificacion': f'REBALANCEO PERPETUO: {componente} tiene desviación de {desv[componente]:.2f}%'
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/data', methods=['GET'])
def get_data():
    """Devuelve todos los datos y métricas calculadas"""
    data = load_data()
    metricas = calcular_metricas(data)
    dca_sugerido = calcular_dca_sugerido(metricas, data)
    
    return jsonify({
        'positions': data['positions'],
        'indicators': data['indicators'],
        'metricas': metricas,
        'dca_sugerido': dca_sugerido,
        'dca_mensual': data['dca_mensual']
    })

@app.route('/api/positions', methods=['POST'])
def update_positions():
    """Actualiza las posiciones"""
    data = load_data()
    data['positions'] = request.json['positions']
    save_data(data)
    return jsonify({'status': 'success'})

@app.route('/api/indicators', methods=['POST'])
def update_indicators():
    """Actualiza los indicadores"""
    data = load_data()
    data['indicators'] = request.json['indicators']
    data['indicators']['ultima_actualizacion'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    save_data(data)
    return jsonify({'status': 'success'})

@app.route('/api/update-prices', methods=['POST'])
def update_prices():
    """Actualiza precios desde Yahoo Finance"""
    data = load_data()
    tickers = request.json.get('tickers', [])
    
    resultados = {}
    for ticker in tickers:
        if ticker == 'CASH' or ticker == 'N/A':
            continue
        try:
            stock = yf.Ticker(ticker)
            hist = stock.history(period='1d')
            if not hist.empty:
                resultados[ticker] = float(hist['Close'].iloc[-1])
        except Exception as e:
            resultados[ticker] = f"Error: {str(e)}"
    
    return jsonify(resultados)

@app.route('/api/update-vwce-ath', methods=['POST'])
def update_vwce_ath():
    """Actualiza VWCE y su ATH 52 semanas"""
    try:
        stock = yf.Ticker('VWCE.DE')
        hist = stock.history(period='1y')
        
        if not hist.empty:
            actual = float(hist['Close'].iloc[-1])
            ath = float(hist['High'].max())
            
            return jsonify({
                'vwce_actual': actual,
                'vwce_ath_52w': ath
            })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
