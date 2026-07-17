import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime

# Page Configuration
st.set_page_config(
    page_title="Supply Chain Risk Intelligence | Command Center",
    page_icon="🛡️",
    layout="wide"
)

# Custom CSS for elite dashboard styling
st.markdown("""
    <style>
    .main-header {font-size: 2.5rem; font-weight: 700; color: #1E3A8A; margin-bottom: 1rem;}
    .metric-card {background-color: #f8f9fa; padding: 1rem; border-radius: 0.5rem; border-left: 5px solid #1E3A8A;}
    .critical {color: #DC2626; font-weight: bold;}
    .high {color: #EA580C; font-weight: bold;}
    .medium {color: #CA8A04; font-weight: bold;}
    .low {color: #16A34A; font-weight: bold;}
    .playbook-section {background-color: #f0f4f8; padding: 1.5rem; border-radius: 0.5rem; margin-top: 1rem;}
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="main-header">🛡️ Supply Chain Risk Intelligence Command Center</div>', unsafe_allow_html=True)
st.markdown(f"*Report Generated: {datetime.now().strftime('%B %d, %Y')} | AI-Driven Risk Assessment Framework*")

# --- Sidebar: Supplier Profile ---
st.sidebar.header("Supplier Profile")
supplier_name = st.sidebar.text_input("Supplier Name", "Apex Components Ltd.")
country = st.sidebar.text_input("Primary Country of Operation", "Vietnam")
category = st.sidebar.selectbox("Spend Category", ["Electronics", "Raw Materials", "Logistics", "Packaging", "Software"])
spend_percentage = st.sidebar.number_input(" % of Total Category Spend", min_value=0.0, max_value=100.0, value=15.0, step=0.5)

st.sidebar.markdown("---")
st.sidebar.info("This tool uses a localized heuristic engine. No external API keys are required for baseline risk modeling.")

# --- Main Panel: Risk Dimensions ---
st.header("1. Risk Dimension Assessment (0-100)")
st.markdown("Adjust sliders to reflect current intelligence. Higher score = Higher Risk.")

col1, col2 = st.columns(2)
with col1:
    geo_risk = st.slider("🌍 Geopolitical Risk", 0, 100, 45, help="Country stability, trade sanctions, tariff exposure, export controls.")
    financial_risk = st.slider("💰 Financial Health Risk", 0, 100, 30, help="Revenue trends, debt ratios, credit rating, layoffs.")
    operational_risk = st.slider("⚙️ Operational Risk", 0, 100, 55, help="Single-site dependency, capacity utilization, quality reject rates.")
with col2:
    concentration_risk = st.slider("🎯 Concentration Risk", 0, 100, 60, help="Spend %, category monopoly risk, switching costs.")
    climate_esg_risk = st.slider("🌱 Climate & ESG Risk", 0, 100, 40, help="Flood/drought exposure, carbon regulatory risk, labor compliance.")
    logistics_risk = st.slider("🚢 Logistics Risk", 0, 100, 50, help="Port congestion, freight volatility, customs complexity, lead time buffers.")

# --- Composite Risk Calculation ---
scores = {
    "Geopolitical": geo_risk,
    "Financial Health": financial_risk,
    "Operational": operational_risk,
    "Concentration": concentration_risk,
    "Climate & ESG": climate_esg_risk,
    "Logistics": logistics_risk
}

composite_score = sum(scores.values()) / len(scores)

if composite_score > 75:
    risk_level = "CRITICAL"
    risk_class = "critical"
    color = "#DC2626"
elif composite_score > 55:
    risk_level = "HIGH"
    risk_class = "high"
    color = "#EA580C"
elif composite_score > 35:
    risk_level = "MEDIUM"
    risk_class = "medium"
    color = "#CA8A04"
else:
    risk_level = "LOW"
    risk_class = "low"
    color = "#16A34A"

# --- Metrics Display ---
st.markdown("---")
st.header("2. Composite Risk Index")
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown(f'<div class="metric-card"><h3>Composite Score</h3><h1 style="color:{color}">{composite_score:.1f} / 100</h1></div>', unsafe_allow_html=True)
with col2:
    st.markdown(f'<div class="metric-card"><h3>Risk Classification</h3><h1 class="{risk_class}">{risk_level}</h1></div>', unsafe_allow_html=True)
with col3:
    st.markdown(f'<div class="metric-card"><h3>Spend Exposure</h3><h1>{spend_percentage}%</h1><p>of {category}</p></div>', unsafe_allow_html=True)

# --- Radar Chart ---
st.header("3. Risk Profile Visualization")
df_radar = pd.DataFrame({
    "Dimension": list(scores.keys()),
    "Risk Score": list(scores.values())
})
fig = px.line_polar(
    df_radar, r="Risk Score", theta="Dimension", line_close=True,
    range_r=[0, 100],
    color_discrete_sequence=[color]
)
fig.update_traces(fill="toself")
fig.update_layout(polar=dict(radialaxis=dict(visible=True, gridcolor="#e0e0e0")), margin=dict(l=20, r=20, t=20, b=20))
st.plotly_chart(fig, use_container_width=True)

# --- Contingency Playbook ---
st.header("4. Contingency Playbook")
st.markdown(f"Triggered for: **{supplier_name}** ({risk_level} RISK)")

# Identify top 2 risk drivers
sorted_risks = sorted(scores.items(), key=lambda x: x[1], reverse=True)
top_risk_1 = sorted_risks[0][0]
top_risk_2 = sorted_risks[1][0]

col1, col2 = st.columns(2)

with col1:
    st.markdown('<div class="playbook-section">', unsafe_allow_html=True)
    st.subheader("⚡ Immediate Actions (0-30 Days)")
    st.markdown(f"- **Activate Monitoring**: Daily check-ins on {top_risk_1} indicators for {supplier_name}.")
    st.markdown("- **Safety Stock**: Increase buffer stock for critical SKUs by 15-20% to absorb near-term shocks.")
    st.markdown("- **Communication**: Request formal business continuity plan (BCP) update from supplier leadership.")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="playbook-section">', unsafe_allow_html=True)
    st.subheader("🔄 Medium-Term (30-90 Days)")
    st.markdown(f"- **Dual-Sourcing**: Initiate RFQ for 30% of volume to mitigate {top_risk_2} exposure.")
    st.markdown("- **Contract Leverage**: Review force majeure and penalty clauses; negotiate stricter SLA terms for on-time delivery.")
    st.markdown("- **Audit**: Deploy third-party audit for ESG and operational compliance at primary and secondary sites.")
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="playbook-section">', unsafe_allow_html=True)
    st.subheader("🎯 Strategic (90+ Days)")
    st.markdown("- **Supply Base Restructuring**: Qualify 2-3 alternative suppliers in geopolitically stable, nearshore regions.")
    st.markdown("- **Design Optimization**: Work with R&D to standardize components, reducing dependency on single-source custom parts.")
    st.markdown("- **Vertical Integration**: Evaluate feasibility of in-house production or strategic equity partnership for critical categories.")
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div class="playbook-section">', unsafe_allow_html=True)
    st.subheader("📋 Alternative Supplier Candidates (Mock Data)")
    alt_df = pd.DataFrame({
        "Candidate": ["GlobalTech Solutions", "Nexus Manufacturing", "EcoSource Industries"],
        "Region": ["Mexico", "Poland", "Vietnam"],
        "Readiness": ["60 Days", "90 Days", "120 Days"],
        "Estimated Switching Cost": ["$150k", "$220k", "$90k"]
    })
    st.dataframe(alt_df, use_container_width=True, hide_index=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.caption("Confidential: For internal use by Global Operations Command Center. AI-assisted heuristic modeling. Validate all high-impact decisions with human analysts.")