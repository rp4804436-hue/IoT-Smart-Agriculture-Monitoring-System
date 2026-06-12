import streamlit as st
import pandas as pd
import time
import os
import sys
import plotly.graph_objects as go

# Fix relative file import paths for isolated script executions
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from python_simulation.virtual_farm import VirtualAgricultureField

st.set_page_config(page_title="IoT Smart Agriculture Dashboard", layout="wide")

# Ensure structural dynamic data storage paths exist safely
DATA_DIR = "data"
DATA_PATH = os.path.join(DATA_DIR, "telemetry_history.csv")
if not os.path.exists(DATA_DIR):
    os.makedirs(DATA_DIR)

# Initialize functional background software session variables
if "farm_engine" not in st.session_state:
    st.session_state.farm_engine = VirtualAgricultureField()
if "telemetry_log" not in st.session_state:
    st.session_state.telemetry_log = pd.DataFrame(columns=[
        "timestamp", "temperature", "humidity", "soil_moisture", "light_intensity", "water_tank_level", "pump_status"
    ])
if "auto_mode" not in st.session_state:
    st.session_state.auto_mode = True

st.title("🚜 IoT-Enabled Smart Agriculture Monitoring System")
st.markdown("---")

# Sidebar Node Parameter Controller Configurations Panel
with st.sidebar:
    st.header("⚙️ Edge Node Configurations")
    st.session_state.auto_mode = st.checkbox("Enable Autonomous Pump Logic", value=st.session_state.auto_mode)
    
    manual_pump_selection = None
    if not st.session_state.auto_mode:
        st.subheader("⚠️ Manual Override Controls")
        if st.button("FORCE PUMP ON", use_container_width=True):
            manual_pump_selection = "ON"
        if st.button("FORCE PUMP OFF", use_container_width=True):
            manual_pump_selection = "OFF"
            
    st.markdown("---")
    st.markdown("**Device Profile:** Operational Virtual Edge Instance")
    st.markdown("**System Output Target:** GitHub Proof of Work Portfolio")

# Step Compute Frame Iteration Step run
current_reading = st.session_state.farm_engine.calculate_next_state(
    manual_pump_override=manual_pump_selection if not st.session_state.auto_mode else None
)

# Convert single structural reading state map into pandas data ledger row
new_row = pd.DataFrame([{k: v for k, v in current_reading.items() if k != 'alerts'}])
st.session_state.telemetry_log = pd.concat([st.session_state.telemetry_log, new_row], ignore_index=True).tail(30)

# Append tracking metrics safely to disk file storage database ledger
new_row.to_csv(DATA_PATH, mode='a', header=not os.path.exists(DATA_PATH), index=False)

# Render Structural System Warning Banner Arrays
if current_reading["alerts"]:
    for alert in current_reading["alerts"]:
        if "CRITICAL" in alert:
            st.error(alert)
        elif "WARNING" in alert:
            st.warning(alert)
        else:
            st.info(alert)
else:
    st.success("✅ System Status Nominal: All edge channels reporting functional environmental ranges.")

# Unified Metric Layout Grid Panel Arrays
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Soil Moisture", f"{current_reading['soil_moisture']}%", delta="-Evaporation" if current_reading['pump_status']=="OFF" else "+Watering Irrigation")
col2.metric("Field Temperature", f"{current_reading['temperature']} °C")
col3.metric("Relative Humidity", f"{current_reading['humidity']}%")
col4.metric("Solar Light Level", f"{int(current_reading['light_intensity'])} Lux")
col5.metric("Water Reservoir Level", f"{current_reading['water_tank_level']}%")

st.markdown("---")

# Multi-Plot Graphical Layout System Columns
g_col1, g_col2 = st.columns(2)

with g_col1:
    st.subheader("💧 Hydraulic Volume vs Moisture Depletion Timeline Tracking")
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=st.session_state.telemetry_log["timestamp"], y=st.session_state.telemetry_log["soil_moisture"], name="Soil Moisture (%)", line=dict(color='#008080', width=3)))
    fig.add_trace(go.Scatter(x=st.session_state.telemetry_log["timestamp"], y=st.session_state.telemetry_log["water_tank_level"], name="Tank Level (%)", line=dict(color='#FF4500', dash='dash')))
    fig.update_layout(xaxis_title="System Timeline Track", yaxis_range=[0, 105], margin=dict(l=20, r=20, t=20, b=20))
    st.plotly_chart(fig, use_container_width=True)

with g_col2:
    st.subheader("⚡ Microcontroller Actuator Relay Output Gate Signal")
    pump_active = 1 if current_reading["pump_status"] == "ON" else 0
    fig_pump = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = pump_active,
        title = {'text': f"RELAY COIL STATUS: {current_reading['pump_status']}"},
        gauge = {
            'axis': {'range': [0, 1], 'tickvals': [0, 1], 'ticktext': ['DE-ENERGIZED (OFF)', 'ENERGIZED (ON)']},
            'bar': {'color': "#228B22" if pump_active else "#B22222"},
        }
    ))
    fig_pump.update_layout(margin=dict(l=20, r=20, t=40, b=20), height=280)
    st.plotly_chart(fig_pump, use_container_width=True)

# Historical Ledger Data Grid Block Display Output Module
st.subheader("📋 Edge Data Packet Logs (Stored Local Database Row Ledgers)")
st.dataframe(st.session_state.telemetry_log.iloc[::-1], use_container_width=True)

# Loop refresh pacing constraints mapping rules
time.sleep(2.0)
st.rerun()