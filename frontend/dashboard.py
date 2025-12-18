import streamlit as st
import requests
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Project Sentinel – Industrial Monitoring",
    layout="wide"
)

# -----------------------------
# Styling (dark corporate theme)
# -----------------------------
st.markdown(
    """
    <style>
        body {
            background-color: #0f1116;
            color: white;
        }
        .stMetric {
            background-color: #1c1f26;
            padding: 15px;
            border-radius: 10px;
        }
        .critical {
            background-color: #8b0000;
            padding: 10px;
            border-radius: 8px;
        }
        .warning {
            background-color: #a67c00;
            padding: 10px;
            border-radius: 8px;
        }
        .healthy {
            background-color: #145a32;
            padding: 10px;
            border-radius: 8px;
        }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# Constants
# -----------------------------
BACKEND_URL = "http://localhost:8000"

ASSETS = [
    "CNC Mill #3",
    "Stamping Press #1",
    "Turbine 7A",
    "Conveyor Motor #2",
    "Hydraulic Pump #4"
]

# -----------------------------
# Helper functions
# -----------------------------
def fetch_asset_data(asset_name: str) -> dict:
    """
    Fetch asset data from backend.
    Falls back to simulated data if backend is unreachable.
    """
    try:
        response = requests.get(
            f"{BACKEND_URL}/asset/{asset_name}",
            timeout=2
        )
        if response.status_code == 200:
            return response.json()
    except Exception:
        pass

    # ---- Fallback (demo-safe) ----
    anomaly_score = 0.82 if asset_name == "Turbine 7A" else np.random.uniform(0.1, 0.4)

    return {
        "asset_name": asset_name,
        "health_score": round(100 - anomaly_score * 100, 1),
        "status": "CRITICAL" if anomaly_score > 0.75 else "NORMAL",
        "anomaly_score": anomaly_score
    }


def build_anomaly_chart():
    x = list(range(100))
    y = [0.1]*60 + list(np.linspace(0.15, 0.9, 40))

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines", name="Anomaly Score"))

    fig.add_hline(y=0.5, line_dash="dash", line_color="yellow", annotation_text="Warning")
    fig.add_hline(y=0.75, line_dash="dash", line_color="red", annotation_text="Critical")

    fig.update_layout(
        height=300,
        plot_bgcolor="#0f1116",
        paper_bgcolor="#0f1116",
        font=dict(color="white"),
        margin=dict(l=20, r=20, t=20, b=20)
    )

    return fig


def build_sensor_chart(title: str, spike: bool = False):
    x = list(range(100))
    y = np.random.normal(0.2, 0.02, 100)

    if spike:
        y[70:] += np.linspace(0.1, 0.6, 30)

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=x, y=y, mode="lines"))

    fig.update_layout(
        title=title,
        height=200,
        plot_bgcolor="#0f1116",
        paper_bgcolor="#0f1116",
        font=dict(color="white"),
        margin=dict(l=10, r=10, t=40, b=10)
    )

    return fig

# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    """
    <div class="critical">
        <h2>CRITICAL ALERT</h2>
    </div>
    """,
    unsafe_allow_html=True
)

col1, col2, col3 = st.columns(3)
col1.metric("Assets Monitored", "14 / 14")
col2.metric("Active Alerts", "1 Critical, 3 Warnings")
col3.metric("Failures Averted (30d)", "5")

st.divider()

# -----------------------------
# LAYOUT
# -----------------------------
left, right = st.columns([1, 3])

# -----------------------------
# LEFT PANEL – ASSET LIST
# -----------------------------
with left:
    st.subheader("Asset Overview")

    selected_asset = None

    for asset in ASSETS:
        data = fetch_asset_data(asset)

        if data["status"] == "CRITICAL":
            css_class = "critical"
        elif data["status"] == "WARNING":
            css_class = "warning"
        else:
            css_class = "healthy"

        if st.button(f"{asset} — {data['health_score']}%", key=asset):
            selected_asset = asset

        st.markdown(
            f"<div class='{css_class}'>Health Score: {data['health_score']}%</div>",
            unsafe_allow_html=True
        )

# -----------------------------
# RIGHT PANEL – DIAGNOSTICS
# -----------------------------
with right:
    asset = selected_asset or "Turbine 7A"
    data = fetch_asset_data(asset)

    st.subheader(f"Diagnostic View — {asset}")

    st.plotly_chart(build_anomaly_chart(), use_container_width=True)

    c1, c2, c3 = st.columns(3)

    with c1:
        st.plotly_chart(
            build_sensor_chart("Bearing Temperature (°C)", spike=True),
            use_container_width=True
        )

    with c2:
        st.plotly_chart(
            build_sensor_chart("Vibration (mm/s)"),
            use_container_width=True
        )

    with c3:
        st.plotly_chart(
            build_sensor_chart("Rotational Speed (RPM)"),
            use_container_width=True
        )

    st.divider()

    a, b, c = st.columns(3)
    a.button("Acknowledge Alert")
    b.button("Create Maintenance Ticket")
    c.button("Dismiss")
