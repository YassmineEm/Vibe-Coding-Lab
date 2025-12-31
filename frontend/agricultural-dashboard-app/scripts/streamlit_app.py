import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime
import time

# Configuration de la page
st.set_page_config(
    page_title="Tableau de Bord Agricole Intelligent",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialisation du session_state pour les données simulées
if 'sensor_data' not in st.session_state:
    st.session_state.sensor_data = {
        'soil_moisture': 45.0,
        'temperature': 24.5,
        'air_humidity': 60.0,
        'history': pd.DataFrame({
            'timestamp': pd.date_range(end=datetime.now(), periods=24, freq='H'),
            'moisture': np.random.uniform(40, 50, 24)
        })
    }

# --- SIDEBAR ---
with st.sidebar:
    st.title("⚙️ Paramètres")
    
    with st.form("input_form"):
        st.subheader("Saisie manuelle")
        new_moisture = st.slider("Humidité du sol (%)", 0, 100, int(st.session_state.sensor_data['soil_moisture']))
        new_temp = st.number_input("Température (°C)", value=st.session_state.sensor_data['temperature'], step=0.1)
        new_humidity = st.slider("Humidité de l'air (%)", 0, 100, int(st.session_state.sensor_data['air_humidity']))
        
        submitted = st.form_submit_button("Mettre à jour les données")
        if submitted:
            # Mise à jour des données (simulée)
            st.session_state.sensor_data['soil_moisture'] = new_moisture
            st.session_state.sensor_data['temperature'] = new_temp
            st.session_state.sensor_data['air_humidity'] = new_humidity
            
            # Mise à jour de l'historique
            new_row = pd.DataFrame({'timestamp': [datetime.now()], 'moisture': [new_moisture]})
            st.session_state.sensor_data['history'] = pd.concat([st.session_state.sensor_data['history'], new_row]).tail(24)
            st.success("Données actualisées avec succès !")

    st.divider()
    
    if st.button("🔄 Actualiser les données (Auto)"):
        with st.spinner("Récupération des données capteurs..."):
            time.sleep(1) # Simulation d'appel API
            st.session_state.sensor_data['soil_moisture'] += np.random.uniform(-2, 2)
            st.rerun()

    st.divider()
    st.subheader("À propos")
    st.info("Cette application aide les agriculteurs à surveiller leurs cultures en temps réel grâce à des capteurs intelligents.")

# --- SECTION A: EN-TÊTE ---
st.title("🌱 Tableau de Bord Agricole Intelligent")
st.write(f"Dernière mise à jour : {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")

st.divider()

# --- SECTION B: CAPTEURS ---
col1, col2, col3 = st.columns(3)

with col1:
    # Gauge pour l'humidité du sol
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = st.session_state.sensor_data['soil_moisture'],
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Humidité du Sol (%)", 'font': {'size': 20}},
        delta = {'reference': 40, 'increasing': {'color': "green"}},
        gauge = {
            'axis': {'range': [None, 100], 'tickwidth': 1},
            'bar': {'color': "darkgreen"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 30], 'color': 'red'},
                {'range': [30, 60], 'color': 'orange'},
                {'range': [60, 100], 'color': 'green'}],
        }
    ))
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
    st.plotly_chart(fig, use_container_width=True)
    st.metric("Humidité du Sol", f"{st.session_state.sensor_data['soil_moisture']:.1f}%", delta="2.5%")

with col2:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.metric("Température", f"{st.session_state.sensor_data['temperature']:.1f}°C", delta="-0.5°C")
    st.progress(st.session_state.sensor_data['temperature'] / 50, text="Niveau de chaleur")

with col3:
    st.markdown("<br><br>", unsafe_allow_html=True)
    st.metric("Humidité de l'Air", f"{st.session_state.sensor_data['air_humidity']:.1f}%", delta="1.2%")
    st.progress(st.session_state.sensor_data['air_humidity'] / 100, text="Humidité relative")

st.divider()

# --- SECTION C: RECOMMANDATIONS ---
st.subheader("📝 Recommandations du système")

recommandations = [
    {"type": "💧 irrigation", "desc": "L'humidité du sol est basse dans la zone Nord. Activer l'arrosage.", "priorite": "Urgent", "couleur": "red"},
    {"type": "🌿 fertilisation", "desc": "Cycle de fertilisation recommandé pour le maïs (Stade de croissance 3).", "priorite": "Normal", "couleur": "green"},
    {"type": "⚠️ alerte", "desc": "Risque de gelée nocturne détecté. Prévoyez une protection des jeunes pousses.", "priorite": "Attention", "couleur": "orange"}
]

for rec in recommandations:
    with st.expander(f"{rec['type'].upper()} - {rec['priorite']}", expanded=True):
        c1, c2 = st.columns([4, 1])
        c1.write(rec['desc'])
        if c2.button("Appliquer", key=rec['desc']):
            st.toast(f"Action '{rec['type']}' lancée avec succès !")

st.divider()

# --- SECTION D: HISTORIQUE ---
st.subheader("📈 Historique de l'humidité du sol (24h)")
hist_df = st.session_state.sensor_data['history'].set_index('timestamp')
st.line_chart(hist_df, y='moisture', color="#2E7D32")

# Pied de page
st.markdown("---")
st.caption("Application développée pour l'agriculture de précision - v1.0")
