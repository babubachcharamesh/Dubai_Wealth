
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import time
from datetime import datetime

# ==================== PAGE CONFIGURATION ====================
st.set_page_config(
    page_title="Wealth of Dubai | Interactive Data Odyssey",
    page_icon="🏙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==================== COMPREHENSIVE CUSTOM CSS ====================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700;900&family=Inter:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,700;1,400&display=swap');

:root {
--gold: #D4AF37;
--gold-light: #F4E4BC;
--gold-dark: #AA8C2C;
--gold-glow: rgba(212, 175, 55, 0.4);
--bg-primary: #060608;
--bg-secondary: #0f0f14;
--bg-card: rgba(18, 18, 24, 0.85);
--text-primary: #ffffff;
--text-secondary: #a0a0b0;
--accent-green: #00E676;
--accent-blue: #2979FF;
--accent-purple: #AA00FF;
--border-subtle: rgba(212, 175, 55, 0.12);
}

/* Base overrides */
.stApp {
background: linear-gradient(135deg, #050505 0%, #0a0a18 30%, #0f0f1a 70%, #050505 100%);
background-attachment: fixed;
color: var(--text-primary);
}

/* Typography */
h1, h2, h3, .cinzel-font {
font-family: 'Cinzel', serif !important;
letter-spacing: 0.5px;
}

p, div, span, li {
font-family: 'Inter', sans-serif;
}

/* Hero Section */
.hero-wrapper {
position: relative;
text-align: center;
padding: 80px 20px 60px;
margin-bottom: 50px;
background: radial-gradient(ellipse at 50% 50%, rgba(212,175,55,0.12) 0%, transparent 60%);
border-bottom: 1px solid var(--border-subtle);
overflow: hidden;
}

.hero-wrapper::before {
content: '';
position: absolute;
top: -50%;
left: -50%;
width: 200%;
height: 200%;
background: conic-gradient(from 0deg, transparent, rgba(212,175,55,0.03), transparent 30%);
animation: rotate 20s linear infinite;
pointer-events: none;
}

@keyframes rotate {
100% { transform: rotate(360deg); }
}

.hero-title {
font-size: clamp(2.5rem, 6vw, 5rem);
font-weight: 900;
background: linear-gradient(135deg, #D4AF37 0%, #F4E4BC 30%, #D4AF37 60%, #AA8C2C 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;
text-shadow: 0 0 40px rgba(212,175,55,0.2);
letter-spacing: 6px;
margin-bottom: 15px;
position: relative;
z-index: 2;
}

.hero-subtitle {
font-size: 1.1rem;
color: var(--text-secondary);
letter-spacing: 4px;
text-transform: uppercase;
font-weight: 300;
position: relative;
z-index: 2;
}

.hero-divider {
width: 100px;
height: 2px;
background: linear-gradient(90deg, transparent, var(--gold), transparent);
margin: 20px auto;
position: relative;
z-index: 2;
}

/* Metric Cards */
.metric-grid {
display: grid;
grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
gap: 20px;
margin: 30px 0;
}

.metric-card {
background: var(--bg-card);
border: 1px solid var(--border-subtle);
border-radius: 20px;
padding: 28px 24px;
backdrop-filter: blur(16px);
-webkit-backdrop-filter: blur(16px);
transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
position: relative;
overflow: hidden;
text-align: center;
}

.metric-card::before {
content: '';
position: absolute;
top: 0;
left: -100%;
width: 100%;
height: 100%;
background: linear-gradient(90deg, transparent, rgba(212,175,55,0.08), transparent);
transition: left 0.7s ease;
}

.metric-card:hover::before {
left: 100%;
}

.metric-card:hover {
transform: translateY(-8px) scale(1.02);
border-color: rgba(212,175,55,0.35);
box-shadow: 0 20px 60px rgba(212,175,55,0.12), 0 0 0 1px rgba(212,175,55,0.1);
}

.metric-icon {
font-size: 2rem;
margin-bottom: 12px;
display: block;
}

.metric-label {
font-size: 0.8rem;
color: var(--text-secondary);
text-transform: uppercase;
letter-spacing: 2px;
margin-bottom: 10px;
font-weight: 600;
}

.metric-value {
font-size: 2rem;
font-weight: 700;
color: var(--gold);
margin: 0;
font-family: 'Cinzel', serif;
line-height: 1.2;
}

.metric-delta {
font-size: 0.85rem;
margin-top: 10px;
font-weight: 600;
padding: 4px 12px;
border-radius: 20px;
display: inline-block;
background: rgba(0, 230, 118, 0.1);
color: var(--accent-green);
}

.metric-delta.negative {
background: rgba(255, 23, 68, 0.1);
color: #FF1744;
}

/* Section Headers */
.section-header {
text-align: center;
margin: 50px 0 30px;
position: relative;
}

.section-title {
font-size: 2.2rem;
color: var(--gold);
margin-bottom: 10px;
font-weight: 700;
}

.section-subtitle {
color: var(--text-secondary);
font-size: 1rem;
max-width: 600px;
margin: 0 auto;
}

/* Timeline */
.timeline-wrapper {
position: relative;
padding: 20px 0;
}

.timeline-line {
position: absolute;
left: 50%;
top: 0;
bottom: 0;
width: 2px;
background: linear-gradient(to bottom, transparent, var(--gold), var(--gold-dark), transparent);
transform: translateX(-50%);
opacity: 0.6;
}

.timeline-row {
display: flex;
justify-content: center;
align-items: flex-start;
margin: 30px 0;
position: relative;
}

.timeline-content-left, .timeline-content-right {
width: 42%;
background: var(--bg-card);
border: 1px solid var(--border-subtle);
border-radius: 16px;
padding: 22px;
backdrop-filter: blur(10px);
transition: all 0.3s ease;
}

.timeline-content-left:hover, .timeline-content-right:hover {
border-color: rgba(212,175,55,0.3);
box-shadow: 0 8px 32px rgba(212,175,55,0.08);
transform: translateX(-5px);
}

.timeline-content-right:hover {
transform: translateX(5px);
}

.timeline-year-badge {
font-family: 'Cinzel', serif;
color: var(--gold);
font-size: 1.3rem;
font-weight: 700;
margin-bottom: 8px;
border-bottom: 1px solid var(--border-subtle);
padding-bottom: 8px;
}

.timeline-dot {
width: 18px;
height: 18px;
background: radial-gradient(circle, var(--gold-light) 0%, var(--gold) 100%);
border-radius: 50%;
position: absolute;
left: 50%;
transform: translateX(-50%);
box-shadow: 0 0 15px var(--gold-glow), 0 0 30px rgba(212,175,55,0.2);
border: 3px solid var(--bg-primary);
z-index: 10;
margin-top: 20px;
}

/* Flip Cards */
.flip-card-container {
perspective: 1000px;
height: 280px;
margin: 15px 0;
}

.flip-card {
position: relative;
width: 100%;
height: 100%;
transition: transform 0.8s;
transform-style: preserve-3d;
cursor: pointer;
}

.flip-card-container:hover .flip-card {
transform: rotateY(180deg);
}

.flip-card-front, .flip-card-back {
position: absolute;
width: 100%;
height: 100%;
backface-visibility: hidden;
-webkit-backface-visibility: hidden;
border-radius: 20px;
padding: 25px;
display: flex;
flex-direction: column;
justify-content: center;
align-items: center;
text-align: center;
border: 1px solid var(--border-subtle);
}

.flip-card-front {
background: var(--bg-card);
backdrop-filter: blur(10px);
}

.flip-card-back {
background: linear-gradient(135deg, rgba(212,175,55,0.15), rgba(18,18,24,0.95));
transform: rotateY(180deg);
backdrop-filter: blur(10px);
}

/* Chart Containers */
.chart-box {
background: var(--bg-card);
border-radius: 20px;
padding: 24px;
border: 1px solid var(--border-subtle);
backdrop-filter: blur(10px);
margin: 15px 0;
transition: all 0.3s ease;
}

.chart-box:hover {
border-color: rgba(212,175,55,0.2);
box-shadow: 0 10px 40px rgba(0,0,0,0.3);
}

/* Data Tables */
.stDataFrame, .dataframe {
background: transparent !important;
}

.dataframe th {
background: rgba(212,175,55,0.15) !important;
color: var(--gold) !important;
font-weight: 700 !important;
text-transform: uppercase;
letter-spacing: 1px;
font-size: 0.8rem;
border-bottom: 1px solid var(--border-subtle) !important;
}

.dataframe td {
background: rgba(18,18,24,0.5) !important;
color: var(--text-primary) !important;
border-bottom: 1px solid rgba(255,255,255,0.05) !important;
font-size: 0.9rem;
}

.dataframe tr:hover td {
background: rgba(212,175,55,0.05) !important;
}

/* Progress Bars */
.stProgress > div > div > div {
background: linear-gradient(90deg, var(--gold-dark), var(--gold), var(--gold-light)) !important;
border-radius: 10px;
box-shadow: 0 0 10px rgba(212,175,55,0.3);
}

/* Tabs Styling */
.stTabs [data-baseweb="tab-list"] {
gap: 8px;
background: rgba(18,18,24,0.6);
padding: 12px;
border-radius: 16px;
border: 1px solid var(--border-subtle);
backdrop-filter: blur(10px);
}

.stTabs [data-baseweb="tab"] {
background: transparent;
border-radius: 12px;
padding: 14px 28px;
color: var(--text-secondary);
font-weight: 600;
border: none;
transition: all 0.3s ease;
font-size: 0.9rem;
letter-spacing: 0.5px;
}

.stTabs [data-baseweb="tab"]:hover {
color: var(--gold);
background: rgba(212,175,55,0.08);
}

.stTabs [aria-selected="true"] {
background: linear-gradient(135deg, rgba(212,175,55,0.2), rgba(212,175,55,0.05)) !important;
color: var(--gold) !important;
border: 1px solid rgba(212,175,55,0.3) !important;
box-shadow: 0 4px 20px rgba(212,175,55,0.1), inset 0 1px 0 rgba(255,255,255,0.1);
font-weight: 700 !important;
}

/* Sidebar */
.css-1d391kg, .css-163ttbj, [data-testid="stSidebar"] {
background: linear-gradient(180deg, #0a0a12 0%, #12121c 100%) !important;
border-right: 1px solid var(--border-subtle);
}

.sidebar-title {
font-family: 'Cinzel', serif;
color: var(--gold);
font-size: 1.2rem;
text-align: center;
padding: 20px 0;
border-bottom: 1px solid var(--border-subtle);
margin-bottom: 20px;
}

.sidebar-metric {
background: rgba(212,175,55,0.05);
border: 1px solid var(--border-subtle);
border-radius: 12px;
padding: 15px;
margin: 10px 0;
text-align: center;
}

.sidebar-metric-value {
font-family: 'Cinzel', serif;
color: var(--gold);
font-size: 1.3rem;
font-weight: 700;
}

.sidebar-metric-label {
    font-size: 0.75rem;
    color: var(--text-secondary);
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 5px;
}

/* Sidebar Navigation Styling */
.stRadio [data-testid="stWidgetLabel"] {
    display: none;
}
.stRadio div[role="radiogroup"] {
    gap: 8px;
    padding-top: 10px;
}
.stRadio div[role="radiogroup"] > label {
    background: rgba(255, 255, 255, 0.03) !important;
    border: 1px solid var(--border-subtle) !important;
    border-radius: 12px !important;
    padding: 12px 16px !important;
    transition: all 0.3s ease !important;
    color: var(--text-secondary) !important;
    margin: 0 !important;
    width: 100% !important;
}
.stRadio div[role="radiogroup"] > label:hover {
    background: rgba(212, 175, 55, 0.1) !important;
    border-color: rgba(212, 175, 55, 0.3) !important;
    transform: translateX(5px);
}
.stRadio div[role="radiogroup"] > label[data-checked="true"] {
    background: linear-gradient(90deg, rgba(212, 175, 55, 0.15), rgba(212, 175, 55, 0.05)) !important;
    border-color: var(--gold) !important;
    color: var(--gold) !important;
    font-weight: 600 !important;
}
.stRadio div[role="radiogroup"] > label div[data-testid="stMarkdownContainer"] p {
    font-size: 0.9rem !important;
}
/* Hide the radio circle */
.stRadio div[role="radiogroup"] div[data-testid="stRadioButtonUI"] {
    display: none;
}

/* Expander */
.streamlit-expanderHeader {
background: var(--bg-card) !important;
border: 1px solid var(--border-subtle) !important;
border-radius: 14px !important;
color: var(--gold) !important;
font-weight: 600 !important;
font-size: 1rem !important;
padding: 16px 20px !important;
}

.streamlit-expanderContent {
background: rgba(10,10,15,0.6) !important;
border: 1px solid var(--border-subtle) !important;
border-top: none !important;
border-radius: 0 0 14px 14px !important;
padding: 20px !important;
}

/* Scrollbar */
::-webkit-scrollbar {
width: 6px;
}
::-webkit-scrollbar-track {
background: var(--bg-primary);
}
::-webkit-scrollbar-thumb {
background: var(--gold-dark);
border-radius: 3px;
}
::-webkit-scrollbar-thumb:hover {
background: var(--gold);
}

/* Animated glow text */
.glow-text {
animation: glow 2s ease-in-out infinite alternate;
}

@keyframes glow {
from { text-shadow: 0 0 5px rgba(212,175,55,0.3); }
to { text-shadow: 0 0 20px rgba(212,175,55,0.6), 0 0 30px rgba(212,175,55,0.3); }
}

/* Section divider */
.gold-divider {
height: 1px;
background: linear-gradient(90deg, transparent, var(--gold), transparent);
margin: 40px 0;
opacity: 0.4;
border: none;
}

/* Info pills */
.info-pill {
display: inline-block;
background: rgba(212,175,55,0.1);
border: 1px solid rgba(212,175,55,0.2);
color: var(--gold-light);
padding: 6px 14px;
border-radius: 20px;
font-size: 0.8rem;
font-weight: 600;
margin: 4px;
letter-spacing: 0.5px;
}

/* Responsive */
@media (max-width: 768px) {
.timeline-line { left: 20px; }
.timeline-content-left, .timeline-content-right { width: 85%; margin-left: 40px; }
.timeline-dot { left: 20px; }
.hero-title { font-size: 2.5rem; letter-spacing: 2px; }
}
</style>
""", unsafe_allow_html=True)

# ==================== SIDEBAR: COMMAND CENTER ====================
with st.sidebar:
    st.markdown('<div class="sidebar-title">🏛️ COMMAND CENTER</div>', unsafe_allow_html=True)

    st.markdown("""
<div class="sidebar-metric">
<div class="sidebar-metric-value">AED 32T</div>
<div class="sidebar-metric-label">D33 Target (10yr)</div>
</div>
<div class="sidebar-metric">
<div class="sidebar-metric-value">$429B</div>
<div class="sidebar-metric-label">ICD AUM 2025</div>
</div>
<div class="sidebar-metric">
<div class="sidebar-metric-value">9,800</div>
<div class="sidebar-metric-label">New Millionaires 2025</div>
</div>
<div class="sidebar-metric">
<div class="sidebar-metric-value">AA</div>
<div class="sidebar-metric-label">S&P Credit Rating</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<hr class='gold-divider' style='margin:20px 0;'>", unsafe_allow_html=True)

    st.markdown("##### ⚡ Quick Navigation")
    
    nav_options = [
        "📜 Historical Odyssey", 
        "📊 Economic Engine", 
        "🏗️ Sectoral Architecture",
        "💰 Capital Magnet", 
        "🏠 Real Estate Empire", 
        "👥 Human Capital",
        "🔮 Future Horizons",
        "🌍 Global Supremacy"
    ]
    
    selected_nav = st.radio(
        "Navigation",
        nav_options,
        label_visibility="collapsed",
        index=0
    )

    st.markdown("<hr class='gold-divider' style='margin:20px 0;'>", unsafe_allow_html=True)

    # Wealth Clock Simulation
    st.markdown("##### ⏱️ Dubai Wealth Clock")
    st.caption("Simulated value generation since D33 launch")

    # Calculate a simulated running value
    d33_start = datetime(2023, 1, 1)
    seconds_elapsed = (datetime.now() - d33_start).total_seconds()
    target_10yr = 32e12  # AED 32 trillion
    seconds_10yr = 10 * 365.25 * 24 * 3600
    current_value = (seconds_elapsed / seconds_10yr) * target_10yr

    st.markdown(f"""
<div style="background: rgba(0,0,0,0.3); border-radius: 12px; padding: 15px; text-align: center; border: 1px solid var(--border-subtle);">
<div style="font-family: 'Cinzel', serif; color: var(--gold); font-size: 1.1rem; font-weight: 700;">
AED {current_value/1e12:.2f}T
</div>
<div style="font-size: 0.7rem; color: var(--text-secondary); margin-top: 5px;">
of AED 32T D33 Target
</div>
</div>
""", unsafe_allow_html=True)

    progress_pct = min(seconds_elapsed / seconds_10yr, 1.0)
    st.progress(progress_pct, text=f"{progress_pct*100:.1f}% of D33 Timeline")

    st.markdown("<hr class='gold-divider' style='margin:20px 0;'>", unsafe_allow_html=True)
    st.caption("📡 Data refreshed: May 2026")
    st.caption("🛰️ Sources: DED, ICD, DLD, FDI Markets, S&P, Henley & Partners")

# ==================== HERO SECTION ====================
st.markdown("""
<div class="hero-wrapper">
<h1 class="hero-title">THE WEALTH OF DUBAI</h1>
<div class="hero-divider"></div>
<p class="hero-subtitle">From Ancient Pearls to Global Economic Supremacy</p>
<p style="color: var(--text-secondary); font-size: 0.95rem; max-width: 700px; margin: 15px auto 0; line-height: 1.6;">
An interactive data odyssey through 8,000 years of economic evolution — from the pearl divers of the Arabian Gulf 
to the sovereign wealth engines of the 21st century, and the trillion-dirham horizons of 2040.
</p>
</div>
""", unsafe_allow_html=True)

# Hero Metrics
st.markdown("""
<div class="metric-grid">
<div class="metric-card">
<span class="metric-icon">💰</span>
<div class="metric-label">GDP 2025-26</div>
<div class="metric-value">AED 560B</div>
<div class="metric-delta">+4.5% Growth (2026 Proj.)</div>
</div>
<div class="metric-card">
<span class="metric-icon">🏛️</span>
<div class="metric-label">ICD AUM</div>
<div class="metric-value">$429 Billion</div>
<div class="metric-delta">→ $602B by 2030</div>
</div>
<div class="metric-card">
<span class="metric-icon">🏠</span>
<div class="metric-label">Real Estate 2025</div>
<div class="metric-value">AED 917B</div>
<div class="metric-delta">+20% YoY | 270K+ Deals</div>
</div>
<div class="metric-card">
<span class="metric-icon">✈️</span>
<div class="metric-label">FDI Inflows 2024</div>
<div class="metric-value">$45.6 Billion</div>
<div class="metric-delta">+48.7% YoY (UAE Total)</div>
</div>
<div class="metric-card">
<span class="metric-icon">👑</span>
<div class="metric-label">HNWI Net Inflow 2025</div>
<div class="metric-value">9,800 Millionaires</div>
<div class="metric-delta">#1 Globally</div>
</div>
<div class="metric-card">
<span class="metric-icon">⚡</span>
<div class="metric-label">Oil in GDP</div>
<div class="metric-value">&lt;1%</div>
<div class="metric-delta">Down from 53% in 2000</div>
</div>
</div>
""", unsafe_allow_html=True)

st.markdown("<hr class='gold-divider'>", unsafe_allow_html=True)

# ==================== MAIN CONTENT AREA ====================
# The content is now controlled by the sidebar navigation
# We use a container to keep things clean
content_container = st.container()

with content_container:
    # We maintain the tab-like headers for consistency but the content is swapped
    st.markdown(f"""
    <div style="background: rgba(212,175,55,0.05); padding: 10px 20px; border-radius: 10px; border-left: 4px solid var(--gold); margin-bottom: 30px;">
        <span style="color: var(--gold); font-family: 'Cinzel', serif; font-size: 0.9rem; letter-spacing: 1px; font-weight: 700;">
            CURRENT SECTION: {selected_nav.upper()}
        </span>
    </div>
    """, unsafe_allow_html=True)

# Helper function for consistent chart layout
def dark_layout(title, height=500):
    return dict(
        title=dict(text=f"<b>{title}</b>", font=dict(size=17, color='#D4AF37', family='Cinzel, serif')),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#e0e0e0', family='Inter, sans-serif', size=12),
        height=height,
        margin=dict(l=60, r=40, t=70, b=50),
        xaxis=dict(
            gridcolor='rgba(212,175,55,0.08)', 
            linecolor='rgba(212,175,55,0.15)',
            zerolinecolor='rgba(212,175,55,0.1)'
        ),
        yaxis=dict(
            gridcolor='rgba(212,175,55,0.08)', 
            linecolor='rgba(212,175,55,0.15)',
            zerolinecolor='rgba(212,175,55,0.1)'
        ),
        legend=dict(
            bgcolor='rgba(18,18,24,0.7)', 
            bordercolor='rgba(212,175,55,0.2)', 
            borderwidth=1,
            font=dict(size=11)
        ),
        hoverlabel=dict(
            bgcolor='rgba(18,18,24,0.95)',
            bordercolor='rgba(212,175,55,0.3)',
            font=dict(size=12, color='white')
        )
    )

# ==================== TAB 1: HISTORICAL ODYSSEY ====================
if selected_nav == "📜 Historical Odyssey":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">📜 Historical Odyssey</h2>
<p class="section-subtitle">From Neolithic settlements to the world's most successful post-oil economy</p>
</div>
""", unsafe_allow_html=True)

    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown("""
<div class="chart-box">
<h4 style="color: var(--gold); margin-bottom: 20px; font-family: 'Cinzel', serif;">Population Growth Trajectory</h4>
</div>
""", unsafe_allow_html=True)

        pop_data = pd.DataFrame({
            'Year': [1900, 1920, 1950, 1960, 1970, 1980, 1990, 2000, 2010, 2020, 2023, 2025, 2040],
            'Population': [10000, 20000, 50000, 59000, 183000, 276000, 473000, 862000, 1837000, 3411000, 3600000, 4000000, 5800000],
            'Era': ['Pearling Peak', 'Pre-Depression', 'Post-Pearl', 'Oil Discovery', 'Federation', 
                   'Infrastructure', 'Diversification', 'Pre-Boom', 'Post-Crisis', 'COVID Era', 
                   'Current', 'Now', '2040 Target']
        })

        fig_pop = go.Figure()
        fig_pop.add_trace(go.Scatter(
            x=pop_data['Year'], y=pop_data['Population'],
            mode='lines+markers',
            line=dict(color='#D4AF37', width=3),
            marker=dict(size=10, color='#0a0a0a', line=dict(color='#D4AF37', width=2)),
            fill='tozeroy',
            fillcolor='rgba(212,175,55,0.1)',
            text=pop_data['Era'],
            hovertemplate='<b>%{text}</b><br>Year: %{x}<br>Population: %{y:,.0f}<extra></extra>'
        ))
        fig_pop.update_layout(**dark_layout("Population Explosion: 10K to 5.8M", 450))
        fig_pop.update_yaxes(type="log", title="Population (Log Scale)")
        st.plotly_chart(fig_pop, use_container_width=True)

    with col2:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 15px;">Key Demographic Milestones</h4>
<div style="margin-bottom: 15px;">
<span class="info-pill">1900</span> <span style="color: var(--text-secondary); font-size: 0.9rem;">~10,000 — Peak pearling era</span>
</div>
<div style="margin-bottom: 15px;">
<span class="info-pill">1950</span> <span style="color: var(--text-secondary); font-size: 0.9rem;">~50,000 — Post-pearl collapse survival</span>
</div>
<div style="margin-bottom: 15px;">
<span class="info-pill">1971</span> <span style="color: var(--text-secondary); font-size: 0.9rem;">~183,000 — UAE Federation formed</span>
</div>
<div style="margin-bottom: 15px;">
<span class="info-pill">2000</span> <span style="color: var(--text-secondary); font-size: 0.9rem;">~862,000 — Pre-real estate boom</span>
</div>
<div style="margin-bottom: 15px;">
<span class="info-pill">2025</span> <span style="color: var(--text-secondary); font-size: 0.9rem;">~4,000,000+ — Nearly 1,000 new residents daily</span>
</div>
<div style="margin-bottom: 15px;">
<span class="info-pill">2040</span> <span style="color: var(--text-secondary); font-size: 0.9rem;">5,800,000 target — Dubai 2040 Urban Master Plan</span>
</div>
<hr style="border-color: var(--border-subtle); margin: 20px 0;">
<p style="color: var(--text-secondary); font-size: 0.85rem; line-height: 1.6;">
<b style="color: var(--gold);">Growth Rate:</b> From 1950 to 2025, population multiplied <b>80x</b>. 
From 2025 to 2040, projected growth of <b>45%</b> to accommodate 25M annual visitors.
</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Interactive Timeline
    st.markdown("""
<div class="section-header" style="margin-top: 40px;">
<h3 class="section-title" style="font-size: 1.8rem;">⏳ The Economic Timeline</h3>
</div>
""", unsafe_allow_html=True)

    timeline_events = [
        ("6000 BC", "Neolithic Era", "Earliest human habitation in the region. Maritime trade routes begin forming with Mesopotamia and the Indus Valley.", "left"),
        ("1590 AD", "Pearl Discovery", "Venetian jeweler Gasparo Balbi documents 'Dibai' as producer of 'the best and most beautiful pearls' in the Arabian Gulf. The *lulu* economy is born.", "right"),
        ("1920s", "Pearling Peak", "Annual pearl exports reach £3 million. Dubai Creek hosts 300+ merchant dhows. Specialized vocabulary emerges: *sujani* (pear-shaped), *sindaali* (pink), *sofri* (yellow), *sinjabassi* (black pearl).", "left"),
        ("1929", "Great Depression", "Global demand collapses. Foreign pearl merchants vanish. Exports plummet to Indian traders at fractions of value. The first existential economic crisis.", "right"),
        ("1937", "Oil Exploration Begins", "Sheikh Saeed bin Maktoum signs agreement with Petroleum Concessions Limited for 60,000 rupees. Britain gains 25-year exclusive exploration rights.", "left"),
        ("1940s", "Cultured Pearl Catastrophe", "Kokichi Mikimoto's Japanese cultured pearls perfect mass production. Dubai's pearl exports crash to £250,000 annually. Population faces starvation — accounts of eating locusts and desert lizards (*dhub*).", "right"),
        ("1949", "End of Pearling", "The last significant pearling fleet departs Dubai Creek. A 400-year economic era ends. Dubai pivots to fishing and smuggling as survival mechanisms.", "left"),
        ("1958", "Oil Discovered (UAE)", "Discovery at Umm Shaif and Murban fields (Abu Dhabi territory). First cargo exported from Jebel Dhanna in 1962. Dubai's own reserves remain modest — a blessing in disguise.", "right"),
        ("1966", "Dubai's Oil", "Fateh field discovered offshore Dubai. Production begins 1969. However, reserves estimated at just ~4 billion barrels vs Abu Dhabi's 90+ billion. Forces early diversification thinking.", "left"),
        ("1971", "Federation", "UAE formed December 2, 1971. Dubai becomes commercial capital while Abu Dhabi holds political capital and hydrocarbon wealth. Sheikh Rashid bin Saeed Al Maktoum begins infrastructure vision.", "right"),
        ("1972", "Port Rashid", "First major modern port opens. Capacity: 1.5 million tons annually. Lays groundwork for maritime logistics supremacy.", "left"),
        ("1979", "Jebel Ali Port", "World's largest man-made harbor opens. Deep-water port accommodates largest container ships. Becomes the anchor of Dubai's trade empire.", "right"),
        ("1985", "JAFZA & Emirates", "Jebel Ali Free Zone (JAFZA) launches with 100% foreign ownership, zero tax, full profit repatriation. Emirates Airline founded with $10M seed capital. Both revolutionize their sectors.", "left"),
        ("1990s", "Tourism Rise", "From 56 hotel rooms in 1960 to global luxury destination. Burj Al Arab concept unveiled 1994. Tourism begins structural shift from transit hub to destination.", "right"),
        ("2000", "Internet City", "Dubai Internet City and Media City launch. First major tech hub in the Middle East. Signals intent to dominate knowledge economy.", "left"),
        ("2004", "DIFC", "Dubai International Financial Centre opens with English common-law framework. Creates $2.5 trillion AUM financial ecosystem. Finance sector GDP share begins rapid climb.", "right"),
        ("2008-09", "Global Financial Crisis", "Real estate bubble bursts. Dubai holds $350B in real estate assets. Abu Dhabi provides $10B bailout via ICD bond. Sovereign wealth restructuring begins.", "left"),
        ("2013", "Dubai 2020", "Expo 2020 bid won. $8.1B infrastructure investment triggers construction super-cycle. Metro expansion, Al Maktoum International Airport Phase 1.", "right"),
        ("2019", "Oil Irrelevance", "Oil contributes <<1% of Dubai GDP. Government oil revenue share drops from 53% (2000) to <17% (2010) to negligible. Diversification complete.", "left"),
        ("2021-22", "Post-COVID Boom", "Dubai emerges as pandemic winner. Zero income tax, open borders, remote work visas attract global capital. Real estate transactions hit record AED 300B+.", "right"),
        ("2023", "D33 Launch", "Dubai Economic Agenda D33 unveiled: AED 32 trillion economic target over 10 years. Focus on digital economy, AI, green energy, advanced manufacturing.", "left"),
        ("2024", "FDI Records", "UAE attracts $45.6B FDI (+48.7% YoY). Dubai ranks #4 globally for greenfield FDI capital, #1 in MEA. ICD AUM reaches $380B.", "right"),
        ("2025", "Wealth Magnet Peak", "Dubai attracts 9,800 net millionaire inflows (#1 globally). Real estate hits AED 917B. ICD AUM reaches $429B. Credit rating AA reaffirmed despite regional conflict.", "left"),
        ("2026", "Current Horizon", "GDP projected at AED 560B with 4.5% growth. Q1 real estate transactions: AED 252B (+31% YoY). Hotel occupancy 76% despite Hormuz tensions. Sovereign net assets at 184% of GDP.", "right"),
    ]

    st.markdown('<div class="timeline-wrapper">', unsafe_allow_html=True)
    st.markdown('<div class="timeline-line"></div>', unsafe_allow_html=True)

    for year, title, desc, side in timeline_events:
        if side == "left":
            st.markdown(f"""
<div class="timeline-row">
<div class="timeline-content-left" style="margin-right: auto;">
<div class="timeline-year-badge">{year} — {title}</div>
<p style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.6; margin: 0;">{desc}</p>
</div>
<div class="timeline-dot"></div>
<div style="width: 42%;"></div>
</div>
""", unsafe_allow_html=True)
        else:
            st.markdown(f"""
<div class="timeline-row">
<div style="width: 42%;"></div>
<div class="timeline-dot"></div>
<div class="timeline-content-right" style="margin-left: auto;">
<div class="timeline-year-badge">{year} — {title}</div>
<p style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.6; margin: 0;">{desc}</p>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)

    # Pearl Economy Deep Dive
    with st.expander("🐚 Deep Dive: The Pearl Economy (1590–1949)"):
        col_p1, col_p2, col_p3 = st.columns(3)
        with col_p1:
            st.markdown("""
<div style="background: rgba(212,175,55,0.05); border-radius: 16px; padding: 20px; border: 1px solid var(--border-subtle);">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif;">Peak Era (1920s)</h4>
<ul style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8; padding-left: 18px;">
<li>Annual exports: <b>£3 million</b></li>
<li>300+ merchant dhows in Creek</li>
<li>Season: May–September (al-ghaws)</li>
<li>Divers: 30–40 breaths per dive</li>
<li>Depths: 10–20 meters</li>
</ul>
</div>
""", unsafe_allow_html=True)
        with col_p2:
            st.markdown("""
<div style="background: rgba(212,175,55,0.05); border-radius: 16px; padding: 20px; border: 1px solid var(--border-subtle);">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif;">Pearl Classification</h4>
<ul style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8; padding-left: 18px;">
<li><b>Sujani</b>: Pear-shaped (premium)</li>
<li><b>Sindaali</b>: Pink hue (rare)</li>
<li><b>Sofri</b>: Yellow/golden</li>
<li><b>Sinjabassi</b>: Black pearl (coveted)</li>
<li><b>Diyyin</b>: Palm pearl baskets</li>
</ul>
</div>
""", unsafe_allow_html=True)
        with col_p3:
            st.markdown("""
<div style="background: rgba(212,175,55,0.05); border-radius: 16px; padding: 20px; border: 1px solid var(--border-subtle);">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif;">Collapse (1930–49)</h4>
<ul style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8; padding-left: 18px;">
<li>1929: Great Depression destroys demand</li>
<li>1930s: Mikimoto cultured pearls perfected</li>
<li>1940s: Exports crash to <b>£250,000</b></li>
<li>1949: Last fleet departs Creek</li>
<li>Starvation: locusts, lizards consumed</li>
</ul>
</div>
""", unsafe_allow_html=True)

# ==================== TAB 2: ECONOMIC ENGINE ====================
elif selected_nav == "📊 Economic Engine":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">📊 The Economic Engine</h2>
<p class="section-subtitle">GDP evolution, fiscal architecture, and the death of oil dependency</p>
</div>
""", unsafe_allow_html=True)

    c1, c2, c3 = st.columns([2, 2, 1])

    with c1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        gdp_data = pd.DataFrame({
            'Year': [1980, 1990, 2000, 2005, 2010, 2015, 2019, 2020, 2021, 2022, 2023, 2024, 2025, 2026],
            'UAE_GDP_B': [30.6, 54.3, 104.2, 162.8, 286.5, 358.9, 421.1, 359.1, 409.0, 507.1, 504.2, 545.0, 580.0, 610.0],
            'Dubai_GDP_B': [5.5, 12.0, 22.0, 37.0, 62.0, 82.0, 105.0, 88.0, 102.0, 122.0, 130.0, 142.0, 152.0, 158.0],
            'Dubai_GDP_AED': [20.2, 44.0, 80.8, 136.0, 228.0, 301.0, 386.0, 323.0, 375.0, 448.0, 477.0, 521.0, 560.0, 580.0]
        })

        fig_gdp = go.Figure()
        fig_gdp.add_trace(go.Scatter(
            x=gdp_data['Year'], y=gdp_data['Dubai_GDP_B'],
            mode='lines+markers', name='Dubai GDP ($B)',
            line=dict(color='#D4AF37', width=4),
            marker=dict(size=8, line=dict(color='#fff', width=1)),
            fill='tonexty', fillcolor='rgba(212,175,55,0.1)'
        ))
        fig_gdp.add_trace(go.Scatter(
            x=gdp_data['Year'], y=gdp_data['UAE_GDP_B'],
            mode='lines+markers', name='UAE Total GDP ($B)',
            line=dict(color='#2979FF', width=3, dash='dot'),
            marker=dict(size=6)
        ))
        fig_gdp.update_layout(**dark_layout("GDP Trajectory: Dubai vs UAE ($ Billion)", 420))
        fig_gdp.update_yaxes(title="USD Billion")
        st.plotly_chart(fig_gdp, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        rev_data = pd.DataFrame({
            'Year': ['2000', '2005', '2010', '2015', '2019', '2024'],
            'Oil_Revenue_Pct': [53, 35, 17, 8, 3, 1],
            'Fees_Revenue_Pct': [20, 35, 55, 62, 68, 72],
            'Other_Revenue_Pct': [27, 30, 28, 30, 29, 27]
        })

        fig_rev = go.Figure()
        fig_rev.add_trace(go.Bar(name='Oil Revenue %', x=rev_data['Year'], y=rev_data['Oil_Revenue_Pct'],
                                marker_color='rgba(255,23,68,0.7)', text=rev_data['Oil_Revenue_Pct'], textposition='auto'))
        fig_rev.add_trace(go.Bar(name='Fees & Services %', x=rev_data['Year'], y=rev_data['Fees_Revenue_Pct'],
                                marker_color='rgba(0,230,118,0.7)', text=rev_data['Fees_Revenue_Pct'], textposition='auto'))
        fig_rev.add_trace(go.Bar(name='Other %', x=rev_data['Year'], y=rev_data['Other_Revenue_Pct'],
                                marker_color='rgba(212,175,55,0.4)', text=rev_data['Other_Revenue_Pct'], textposition='auto'))
        fig_rev.update_layout(barmode='stack', **dark_layout("Government Revenue: The Death of Oil (%)", 420))
        fig_rev.update_yaxes(title="Percentage")
        st.plotly_chart(fig_rev, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c3:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 20px;">Fiscal Buffers</h4>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">Gov Net Assets/GDP</span>
<span style="color: var(--gold); font-weight: 700;">184%</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 92%; height: 100%; background: linear-gradient(90deg, var(--gold-dark), var(--gold)); border-radius: 10px;"></div>
</div>
</div>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">Budget Surplus (avg 21-25)</span>
<span style="color: var(--gold); font-weight: 700;">5.6%</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 70%; height: 100%; background: linear-gradient(90deg, var(--accent-green), #69F0AE); border-radius: 10px;"></div>
</div>
</div>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">Non-Oil GDP Share</span>
<span style="color: var(--gold); font-weight: 700;">75%</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 75%; height: 100%; background: linear-gradient(90deg, var(--accent-blue), #82B1FF); border-radius: 10px;"></div>
</div>
</div>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">FDI Stock/GDP</span>
<span style="color: var(--gold); font-weight: 700;">50%+</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 50%; height: 100%; background: linear-gradient(90deg, var(--accent-purple), #E040FB); border-radius: 10px;"></div>
</div>
</div>

<hr style="border-color: var(--border-subtle); margin: 20px 0;">
<p style="color: var(--text-secondary); font-size: 0.8rem; line-height: 1.6;">
<b style="color: var(--gold);">S&P Global:</b> "One of the world's largest fiscal buffers. AA rating reaffirmed with stable outlook during active regional conflict."
</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Oil Discovery & Infrastructure Timeline
    col_inf1, col_inf2 = st.columns([1, 1])
    with col_inf1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        infra_data = pd.DataFrame({
            'Project': ['Port Rashid', 'Jebel Ali Port', 'JAFZA', 'DXB Airport T1', 'Emirates Airline', 'Dubai Internet City', 'DIFC', 'Burj Khalifa', "Al Maktoum Int'l", 'Expo 2020 Site'],
            'Year': [1972, 1979, 1985, 1983, 1985, 2000, 2004, 2010, 2013, 2021],
            'Investment_Class': ['Logistics', 'Logistics', 'Trade', 'Aviation', 'Aviation', 'Technology', 'Finance', 'Real Estate', 'Aviation', 'Tourism'],
            'Impact_Score': [75, 95, 90, 85, 92, 78, 88, 80, 82, 85]
        })
        fig_inf = px.scatter(infra_data, x='Year', y='Impact_Score', size='Impact_Score', color='Investment_Class',
                            color_discrete_sequence=['#D4AF37', '#2979FF', '#00E676', '#AA00FF', '#FF1744'],
                            hover_name='Project', size_max=25,
                            title="Strategic Infrastructure: The Foundation of Wealth")
        fig_inf.update_layout(**dark_layout("", 450))
        fig_inf.update_traces(marker=dict(line=dict(color='#fff', width=1)))
        st.plotly_chart(fig_inf, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_inf2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        # Sankey diagram: Oil Revenue → Sectors → Wealth
        fig_sankey = go.Figure(data=[go.Sankey(
            arrangement = "snap",
            node = dict(
                pad = 15,
                thickness = 20,
                line = dict(color = "rgba(212,175,55,0.3)", width = 0.5),
                label = ["Oil Revenue (1966-90)", "Trade & Logistics", "Real Estate", "Tourism", "Finance", "Technology", "Sovereign Wealth (ICD)", "Global Assets", "Domestic Infrastructure"],
                color = ["#FF1744", "#D4AF37", "#2979FF", "#00E676", "#AA00FF", "#FF9100", "#FFD700", "#69F0AE", "#82B1FF"]
            ),
            link = dict(
                source = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 6],
                target = [1, 2, 3, 4, 5, 6, 6, 6, 6, 6, 6, 7, 8],
                value =  [25, 20, 15, 15, 10, 15, 10, 8, 6, 6, 4, 20, 15],
                color = ["rgba(255,23,68,0.3)", "rgba(41,121,255,0.3)", "rgba(0,230,118,0.3)", 
                        "rgba(170,0,255,0.3)", "rgba(255,145,0,0.3)", "rgba(255,215,0,0.3)",
                        "rgba(212,175,55,0.2)", "rgba(212,175,55,0.2)", "rgba(212,175,55,0.2)",
                        "rgba(212,175,55,0.2)", "rgba(212,175,55,0.2)", "rgba(0,230,118,0.2)", "rgba(41,121,255,0.2)"]
            )
        )])
        fig_sankey.update_layout(**dark_layout("Wealth Flow: Oil → Sectors → Sovereign Power", 450))
        st.plotly_chart(fig_sankey, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 3: SECTORAL ARCHITECTURE ====================
elif selected_nav == "🏗️ Sectoral Architecture":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">🏗️ Sectoral Architecture</h2>
<p class="section-subtitle">The seven pillars of Dubai's trillion-dirham diversified economy</p>
</div>
""", unsafe_allow_html=True)

    # Sector Sunburst + Cards
    col_sec1, col_sec2 = st.columns([3, 2])

    with col_sec1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        sector_hierarchy = pd.DataFrame({
            'Sector': ['Trade & Logistics', 'Trade & Logistics', 'Trade & Logistics', 
                      'Financial Services', 'Financial Services',
                      'Tourism & Hospitality', 'Tourism & Hospitality', 'Tourism & Hospitality',
                      'Real Estate', 'Real Estate',
                      'Technology', 'Technology',
                      'Manufacturing', 'Manufacturing',
                      'Oil & Gas'],
            'Subsector': ['Jebel Ali Port', 'DXB Airport', 'Free Zones',
                         'DIFC', 'Banking & Insurance',
                         'Hotels', 'Retail', 'Entertainment',
                         'Residential', 'Commercial',
                         'AI & Blockchain', 'Digital Services',
                         'Industrial', 'Processing',
                         'Upstream'],
            'Value': [12, 8, 7, 8, 4, 7, 4, 3, 5, 3, 4, 3, 3, 2, 0.5],
            'Parent': ['Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total', 'Total']
        })

        fig_sun = px.sunburst(sector_hierarchy, path=['Sector', 'Subsector'], values='Value',
                             color='Sector',
                             color_discrete_map={
                                 'Trade & Logistics': '#D4AF37',
                                 'Financial Services': '#2979FF',
                                 'Tourism & Hospitality': '#00E676',
                                 'Real Estate': '#FF9100',
                                 'Technology': '#AA00FF',
                                 'Manufacturing': '#00BCD4',
                                 'Oil & Gas': '#FF1744'
                             })
        fig_sun.update_layout(**dark_layout("GDP Composition: Sectoral Sunburst (% Contribution)", 550))
        fig_sun.update_traces(textfont=dict(color='white', size=11), insidetextorientation='radial')
        st.plotly_chart(fig_sun, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_sec2:
        sectors = [
            ("Trade & Logistics", "27%", "AED 151B", "Jebel Ali: world's largest man-made harbor. DXB: 3rd busiest globally. 270K+ companies in free zones.", "#D4AF37"),
            ("Financial Services", "12%", "AED 67B", "DIFC: $2.5T AUM ecosystem. 72% of AIT FDI projects globally. Common-law courts.", "#2979FF"),
            ("Tourism", "11-20%", "AED 61-112B", "76% hotel occupancy Q1 2026. 25M visitor target by 2040. 18,700 deals worth AED 66.8B in May 2025.", "#00E676"),
            ("Real Estate", "8%", "AED 45B", "AED 917B transactions (2025). 270K+ deals. 56.6% resident investors. Women: AED 154B invested.", "#FF9100"),
            ("Technology", "7%", "AED 39B", "12% sector growth. 58% of FDI projects high/medium-tech. VARA crypto hub. AI transformation agenda.", "#AA00FF"),
            ("Manufacturing", "~6%", "AED 34B", "Industrial zones expanding under D33. Greenfield manufacturing FDI rising. Aerospace & pharma targets.", "#00BCD4"),
            ("Oil & Gas", "<1%", "<AED 6B", "From 53% of gov't revenue (2000) to negligible. Fateh field mature. Strategic reserve, not revenue driver.", "#FF1744"),
        ]

        for name, pct, val, desc, color in sectors:
            st.markdown(f"""
<div style="background: var(--bg-card); border-radius: 14px; padding: 16px; border: 1px solid var(--border-subtle); margin-bottom: 12px; border-left: 4px solid {color};">
<div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 6px;">
<span style="color: {color}; font-weight: 700; font-size: 1rem;">{name}</span>
<span style="background: {color}20; color: {color}; padding: 3px 10px; border-radius: 12px; font-size: 0.8rem; font-weight: 700;">{pct}</span>
</div>
<div style="color: var(--gold-light); font-size: 0.9rem; font-weight: 600; margin-bottom: 4px;">{val}</div>
<div style="color: var(--text-secondary); font-size: 0.8rem; line-height: 1.5;">{desc}</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Sector Evolution Over Time
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    years = [1980, 1990, 2000, 2010, 2015, 2020, 2024, 2026]
    sector_evolution = pd.DataFrame({
        'Year': years,
        'Trade_Logistics': [35, 32, 30, 28, 27, 26, 27, 27],
        'Finance': [5, 7, 10, 12, 13, 12, 12, 12],
        'Tourism': [3, 8, 12, 15, 16, 12, 15, 16],
        'Real_Estate': [8, 10, 15, 18, 14, 10, 9, 8],
        'Technology': [0, 1, 3, 5, 6, 7, 7, 7],
        'Manufacturing': [10, 8, 7, 6, 6, 6, 6, 6],
        'Oil_Gas': [35, 30, 20, 8, 4, 2, 1, 0.5]
    })

    fig_stack = go.Figure()
    colors_stack = ['#D4AF37', '#2979FF', '#00E676', '#FF9100', '#AA00FF', '#00BCD4', '#FF1744']
    labels = ['Trade & Logistics', 'Financial Services', 'Tourism', 'Real Estate', 'Technology', 'Manufacturing', 'Oil & Gas']

    for i, col in enumerate(['Trade_Logistics', 'Finance', 'Tourism', 'Real_Estate', 'Technology', 'Manufacturing', 'Oil_Gas']):
        fig_stack.add_trace(go.Scatter(
            x=sector_evolution['Year'], y=sector_evolution[col],
            mode='lines', stackgroup='one', name=labels[i],
            line=dict(width=0.5, color=colors_stack[i]),
            fillcolor=f'rgba({int(colors_stack[i][1:3], 16)}, {int(colors_stack[i][3:5], 16)}, {int(colors_stack[i][5:7], 16)}, 0.7)'
        ))
    fig_stack.update_layout(**dark_layout("Sectoral Evolution: The Great Diversification (1980–2026)", 500))
    fig_stack.update_yaxes(title="GDP Share (%)")
    st.plotly_chart(fig_stack, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 4: CAPITAL MAGNET (FDI) ====================
elif selected_nav == "💰 Capital Magnet":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">💰 The Capital Magnet</h2>
<p class="section-subtitle">Foreign direct investment, venture capital, and sovereign wealth architecture</p>
</div>
""", unsafe_allow_html=True)

    col_fdi1, col_fdi2, col_fdi3 = st.columns([2, 2, 1])

    with col_fdi1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        fdi_timeline = pd.DataFrame({
            'Year': [2018, 2019, 2020, 2021, 2022, 2023, 2024],
            'UAE_FDI_B': [10.4, 13.9, 19.9, 20.7, 22.7, 30.7, 45.6],
            'Dubai_FDI_B': [7.2, 8.5, 10.1, 11.8, 12.8, 10.7, 14.2],
            'Global_Rank': [25, 22, 18, 15, 12, 5, 4]
        })
        fig_fdi = go.Figure()
        fig_fdi.add_trace(go.Bar(
            x=fdi_timeline['Year'], y=fdi_timeline['UAE_FDI_B'],
            name='UAE Total FDI ($B)', marker_color='rgba(41,121,255,0.8)',
            text=fdi_timeline['UAE_FDI_B'], textposition='outside',
            textfont=dict(color='white')
        ))
        fig_fdi.add_trace(go.Bar(
            x=fdi_timeline['Year'], y=fdi_timeline['Dubai_FDI_B'],
            name='Dubai FDI ($B)', marker_color='rgba(212,175,55,0.9)',
            text=fdi_timeline['Dubai_FDI_B'], textposition='outside',
            textfont=dict(color='white')
        ))
        fig_fdi.update_layout(barmode='group', **dark_layout("FDI Inflows: The Capital Acceleration ($ Billion)", 420))
        fig_fdi.update_yaxes(title="USD Billion")
        st.plotly_chart(fig_fdi, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_fdi2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        # Radar chart: Dubai vs peers across FDI dimensions
        categories = ['Greenfield Capital', 'Job Creation', 'Tech Projects', 'FinTech Jobs', 'E-commerce Jobs', 'Project Count']
        dubai = [95, 88, 98, 100, 100, 92]
        singapore = [90, 85, 85, 78, 75, 88]
        london = [88, 90, 80, 82, 80, 85]
        phoenix = [100, 80, 75, 70, 65, 95]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(r=dubai, theta=categories, fill='toself', name='Dubai',
                                            fillcolor='rgba(212,175,55,0.3)', line=dict(color='#D4AF37', width=3)))
        fig_radar.add_trace(go.Scatterpolar(r=singapore, theta=categories, fill='toself', name='Singapore',
                                            fillcolor='rgba(0,230,118,0.15)', line=dict(color='#00E676', width=2)))
        fig_radar.add_trace(go.Scatterpolar(r=london, theta=categories, fill='toself', name='London',
                                            fillcolor='rgba(41,121,255,0.15)', line=dict(color='#2979FF', width=2)))
        fig_radar.add_trace(go.Scatterpolar(r=phoenix, theta=categories, fill='toself', name='Phoenix',
                                            fillcolor='rgba(255,23,68,0.15)', line=dict(color='#FF1744', width=2)))
        fig_radar.update_layout(
            polar=dict(radialaxis=dict(visible=True, range=[0, 100], gridcolor='rgba(212,175,55,0.1)'),
                      bgcolor='rgba(0,0,0,0)'),
            **dark_layout("Global FDI Supremacy: Dubai vs Peers (Indexed)", 420)
        )
        st.plotly_chart(fig_radar, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_fdi3:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 20px;">2024 Records</h4>

<div style="margin-bottom: 18px; padding-bottom: 18px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Global Rank</div>
<div style="color: var(--gold); font-size: 1.8rem; font-family: 'Cinzel', serif; font-weight: 700;">#4</div>
<div style="color: var(--accent-green); font-size: 0.85rem;">↑ from #5 in 2023</div>
</div>

<div style="margin-bottom: 18px; padding-bottom: 18px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">MEA Rank</div>
<div style="color: var(--gold); font-size: 1.8rem; font-family: 'Cinzel', serif; font-weight: 700;">#1</div>
<div style="color: var(--accent-green); font-size: 0.85rem;">↑ from #2 in 2023</div>
</div>

<div style="margin-bottom: 18px; padding-bottom: 18px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Jobs Created</div>
<div style="color: var(--gold); font-size: 1.8rem; font-family: 'Cinzel', serif; font-weight: 700;">58,680</div>
<div style="color: var(--accent-green); font-size: 0.85rem;">+31% YoY</div>
</div>

<div>
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Cumulative FDI</div>
<div style="color: var(--gold); font-size: 1.4rem; font-family: 'Cinzel', serif; font-weight: 700;">AED 423B+</div>
<div style="color: var(--text-secondary); font-size: 0.8rem;">Since 2015</div>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # FDI by Sector + VC Data
    col_fdidetail1, col_fdidetail2 = st.columns([1, 1])

    with col_fdidetail1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        fdi_sectors = pd.DataFrame({
            'Sector': ['Software & IT', 'Business Services', 'Financial Services', 'Real Estate', 'Tourism', 'Industrial', 'Retail', 'Transport'],
            'Projects_2024': [185, 142, 98, 76, 65, 54, 48, 42],
            'Capital_AED_B': [18.5, 12.3, 22.1, 15.8, 8.2, 6.4, 4.1, 5.8]
        })
        fig_fdi_sec = px.treemap(fdi_sectors, path=['Sector'], values='Capital_AED_B',
                                color='Projects_2024', color_continuous_scale=['#1a1a2e', '#D4AF37'],
                                hover_data=['Projects_2024'])
        fig_fdi_sec.update_layout(**dark_layout("FDI Capital by Sector (AED Billion, 2024)", 450))
        fig_fdi_sec.update_traces(textfont=dict(color='white', size=13))
        st.plotly_chart(fig_fdi_sec, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_fdidetail2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        vc_data = pd.DataFrame({
            'Year': [2021, 2022, 2023, 2024],
            'VC_Funding_AED_B': [1.8, 2.29, 0.873, 0.815],
            'Deal_Count': [45, 62, 79, 110],
            'Avg_Deal_Size_M': [40, 37, 11, 7.4]
        })

        fig_vc = make_subplots(specs=[[{"secondary_y": True}]])
        fig_vc.add_trace(go.Bar(x=vc_data['Year'], y=vc_data['Deal_Count'], name='Deal Count',
                               marker_color='rgba(212,175,55,0.8)', text=vc_data['Deal_Count'], textposition='outside'),
                        secondary_y=False)
        fig_vc.add_trace(go.Scatter(x=vc_data['Year'], y=vc_data['VC_Funding_AED_B'], name='VC Funding (AED B)',
                                    mode='lines+markers', line=dict(color='#00E676', width=3),
                                    marker=dict(size=10)), secondary_y=True)
        fig_vc.update_layout(**dark_layout("Venture Capital: Volume Surge Despite Global Downturn", 450))
        fig_vc.update_yaxes(title_text="Deal Count", secondary_y=False)
        fig_vc.update_yaxes(title_text="AED Billion", secondary_y=True)
        st.plotly_chart(fig_vc, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Sovereign Wealth Deep Dive
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("""
<div class="section-header" style="margin-top: 30px;">
<h3 class="section-title" style="font-size: 1.8rem;">🏛️ Sovereign Wealth Architecture</h3>
</div>
""", unsafe_allow_html=True)

    col_icd1, col_icd2, col_icd3 = st.columns([2, 2, 1])

    with col_icd1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        icd_growth = pd.DataFrame({
            'Year': [2015, 2018, 2020, 2022, 2024, 2025, 2030],
            'AUM_B': [180, 230, 260, 320, 380, 429, 602],
            'Type': ['Actual', 'Actual', 'Actual', 'Actual', 'Actual', 'Actual', 'Target']
        })
        colors_icd = ['#D4AF37' if t == 'Actual' else '#00E676' for t in icd_growth['Type']]
        fig_icd = go.Figure()
        fig_icd.add_trace(go.Bar(
            x=icd_growth['Year'], y=icd_growth['AUM_B'],
            marker_color=colors_icd,
            text=icd_growth['AUM_B'], textposition='outside',
            textfont=dict(color='white', size=12)
        ))
        # Add target line
        fig_icd.add_hline(y=602, line_dash="dash", line_color="#00E676", 
                         annotation_text="2030 Target: $602B", annotation_position="top right",
                         annotation_font_color="#00E676")
        fig_icd.update_layout(**dark_layout("ICD AUM Growth Trajectory ($ Billion)", 400))
        fig_icd.update_yaxes(title="USD Billion")
        st.plotly_chart(fig_icd, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_icd2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        icd_portfolio = pd.DataFrame({
            'Asset_Class': ['Public Equities', 'Private Equity', 'Real Estate', 'Infrastructure', 'Fixed Income', 'Alternatives'],
            'Allocation_Pct': [25, 20, 18, 15, 12, 10],
            'Value_B': [107, 86, 77, 64, 51, 44]
        })
        fig_icd_pie = px.pie(icd_portfolio, values='Allocation_Pct', names='Asset_Class', hole=0.55,
                            color_discrete_sequence=['#D4AF37', '#2979FF', '#FF9100', '#00E676', '#AA00FF', '#00BCD4'])
        fig_icd_pie.update_layout(**dark_layout("ICD Portfolio Allocation (2025)", 400))
        fig_icd_pie.update_traces(textinfo='label+percent', textfont=dict(size=11, color='white'),
                                 marker=dict(line=dict(color='#0a0a0a', width=2)))
        fig_icd_pie.add_annotation(text=f"<b>$429B</b><br>AUM", x=0.5, y=0.5, font=dict(size=16, color='#D4AF37', family='Cinzel'),
                                  showarrow=False)
        st.plotly_chart(fig_icd_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_icd3:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 20px;">ICD Holdings</h4>

<div style="margin-bottom: 14px;">
<div style="color: var(--text-secondary); font-size: 0.8rem;">Emirates NBD</div>
<div style="color: var(--gold-light); font-weight: 600;">Largest UAE Bank</div>
</div>
<div style="margin-bottom: 14px;">
<div style="color: var(--text-secondary); font-size: 0.8rem;">Emirates Airline</div>
<div style="color: var(--gold-light); font-weight: 600;">$30B+ Revenue</div>
</div>
<div style="margin-bottom: 14px;">
<div style="color: var(--text-secondary); font-size: 0.8rem;">dnata</div>
<div style="color: var(--gold-light); font-weight: 600;">Global Aviation Services</div>
</div>
<div style="margin-bottom: 14px;">
<div style="color: var(--text-secondary); font-size: 0.8rem;">DUBAL</div>
<div style="color: var(--gold-light); font-weight: 600;">Aluminum & Industrial</div>
</div>
<div style="margin-bottom: 14px;">
<div style="color: var(--text-secondary); font-size: 0.8rem;">Emaar Properties</div>
<div style="color: var(--gold-light); font-weight: 600;">Real Estate Giant</div>
</div>
<div>
<div style="color: var(--text-secondary); font-size: 0.8rem;">Global Reach</div>
<div style="color: var(--gold-light); font-weight: 600;">85 Countries</div>
</div>

<hr style="border-color: var(--border-subtle); margin: 20px 0;">
<div style="color: var(--text-secondary); font-size: 0.8rem; line-height: 1.6;">
Alternative assets: <b style="color: var(--gold);">35-66%</b> of portfolio depending on classification methodology.
</div>
</div>
""", unsafe_allow_html=True)

# ==================== TAB 5: REAL ESTATE EMPIRE ====================
elif selected_nav == "🏠 Real Estate Empire":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">🏠 The Real Estate Empire</h2>
<p class="section-subtitle">AED 917 billion in 2025 transactions: anatomy of the world's most dynamic property market</p>
</div>
""", unsafe_allow_html=True)

    # Top metrics
    st.markdown("""
<div class="metric-grid">
<div class="metric-card">
<span class="metric-icon">📈</span>
<div class="metric-label">2025 Total Value</div>
<div class="metric-value">AED 917B</div>
<div class="metric-delta">$249.7B | +20% YoY</div>
</div>
<div class="metric-card">
<span class="metric-icon">📝</span>
<div class="metric-label">2025 Transactions</div>
<div class="metric-value">270,000+</div>
<div class="metric-delta">+20% number YoY</div>
</div>
<div class="metric-card">
<span class="metric-icon">👩</span>
<div class="metric-label">Women Investors</div>
<div class="metric-value">AED 154B</div>
<div class="metric-delta">76,700 deals | +31% value</div>
</div>
<div class="metric-card">
<span class="metric-icon">🌍</span>
<div class="metric-label">Foreign Investment</div>
<div class="metric-value">AED 148B</div>
<div class="metric-delta">Q1 2026 | +26% YoY</div>
</div>
<div class="metric-card">
<span class="metric-icon">🏦</span>
<div class="metric-label">Mortgage Q3 2025</div>
<div class="metric-value">AED 22.5B</div>
<div class="metric-delta">11,500 transactions | +19% YoY</div>
</div>
<div class="metric-card">
<span class="metric-icon">🎯</span>
<div class="metric-label">2033 Strategy Target</div>
<div class="metric-value">AED 1T</div>
<div class="metric-delta">+70% volume increase target</div>
</div>
</div>
""", unsafe_allow_html=True)

    col_re1, col_re2 = st.columns([3, 2])

    with col_re1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        re_monthly = pd.DataFrame({
            'Month': ['Jan 2025', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec', 'Jan 2026', 'Feb', 'Mar'],
            'Value_AED_B': [45, 52, 68, 48, 66.8, 58, 62, 55, 72, 78, 85, 92, 78, 82, 92],
            'Volume_K': [18, 21, 28, 19, 26, 22, 24, 21, 27, 30, 32, 35, 28, 30, 32]
        })
        fig_re = make_subplots(specs=[[{"secondary_y": True}]])
        fig_re.add_trace(go.Scatter(x=re_monthly['Month'], y=re_monthly['Value_AED_B'],
                                     mode='lines+markers', name='Value (AED B)',
                                     line=dict(color='#D4AF37', width=3),
                                     marker=dict(size=8, line=dict(color='white', width=1)),
                                     fill='tozeroy', fillcolor='rgba(212,175,55,0.1)'),
                          secondary_y=False)
        fig_re.add_trace(go.Bar(x=re_monthly['Month'], y=re_monthly['Volume_K'],
                               name='Volume (K deals)', marker_color='rgba(41,121,255,0.6)',
                               text=re_monthly['Volume_K'], textposition='outside',
                               textfont=dict(size=9, color='white')),
                        secondary_y=True)
        fig_re.update_layout(**dark_layout("Real Estate Pulse: Monthly Transaction Value & Volume", 480))
        fig_re.update_yaxes(title_text="AED Billion", secondary_y=False)
        fig_re.update_yaxes(title_text="Thousand Deals", secondary_y=True)
        st.plotly_chart(fig_re, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_re2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        investor_demo = pd.DataFrame({
            'Category': ['Resident Investors', 'Foreign Investors', 'Women Investors', 'New Investors', 'Repeat Investors'],
            'Value_AED_B': [387, 530, 154, 298, 619],
            'Deals': [146300, 123700, 76700, 129600, 140400],
            'Pct': [56.6, 43.4, 22.5, 48.0, 52.0]
        })
        fig_inv = go.Figure()
        fig_inv.add_trace(go.Bar(
            y=investor_demo['Category'], x=investor_demo['Value_AED_B'], orientation='h',
            marker_color=['#D4AF37', '#2979FF', '#FF69B4', '#00E676', '#AA00FF'],
            text=investor_demo['Value_AED_B'], textposition='outside',
            textfont=dict(color='white', size=11)
        ))
        fig_inv.update_layout(**dark_layout("2025 Investor Demographics (AED Billion)", 480))
        fig_inv.update_xaxes(title="AED Billion")
        st.plotly_chart(fig_inv, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Q1 2026 Deep Dive
    with st.expander("🔍 Q1 2026 Real Estate Deep Dive"):
        col_q1_1, col_q1_2, col_q1_3 = st.columns(3)
        with col_q1_1:
            st.markdown("""
<div style="background: var(--bg-card); border-radius: 16px; padding: 20px; border: 1px solid var(--border-subtle);">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif;">Q1 2026 Overview</h4>
<ul style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8; padding-left: 18px;">
<li>Total Value: <b style="color: var(--gold);">AED 252B</b></li>
<li>Transactions: <b style="color: var(--gold);">718,160 procedures</b></li>
<li>Value Growth: <b style="color: var(--accent-green);">+31% YoY</b></li>
<li>Volume Growth: <b style="color: var(--accent-green);">+6% YoY</b></li>
<li>Investments: <b style="color: var(--gold);">AED 173B</b> (57,744 deals)</li>
</ul>
</div>
""", unsafe_allow_html=True)
        with col_q1_2:
            st.markdown("""
<div style="background: var(--bg-card); border-radius: 16px; padding: 20px; border: 1px solid var(--border-subtle);">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif;">Investor Breakdown Q1</h4>
<ul style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8; padding-left: 18px;">
<li>Total Investors: <b style="color: var(--gold);">48,448</b> (+8%)</li>
<li>New Investors: <b style="color: var(--gold);">29,312</b> (+14%)</li>
<li>Women: <b style="color: var(--gold);">AED 32B</b> (15,540 deals)</li>
<li>Foreign Value: <b style="color: var(--gold);">AED 148.35B</b> (+26%)</li>
<li>Luxury Segment: <b style="color: var(--gold);">AED 87.71B</b> (+26%)</li>
</ul>
</div>
""", unsafe_allow_html=True)
        with col_q1_3:
            st.markdown("""
<div style="background: var(--bg-card); border-radius: 16px; padding: 20px; border: 1px solid var(--border-subtle);">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif;">2033 Strategy</h4>
<ul style="color: var(--text-secondary); font-size: 0.9rem; line-height: 1.8; padding-left: 18px;">
<li>Target Volume: <b style="color: var(--gold);">AED 1 Trillion</b></li>
<li>Required Growth: <b style="color: var(--gold);">+70%</b> from 2025</li>
<li>Focus: <b style="color: var(--gold);">Sustainable development</b></li>
<li>Focus: <b style="color: var(--gold);">Investor experience</b></li>
<li>Focus: <b style="color: var(--gold);">Tokenization & PropTech</b></li>
</ul>
</div>
""", unsafe_allow_html=True)

# ==================== TAB 6: HUMAN CAPITAL ====================
elif selected_nav == "👥 Human Capital":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">👥 Human Capital</h2>
<p class="section-subtitle">Population dynamics, millionaire migration, and the talent engine of 2040</p>
</div>
""", unsafe_allow_html=True)

    col_pop1, col_pop2 = st.columns([2, 1])

    with col_pop1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        pop_detailed = pd.DataFrame({
            'Year': [1900, 1930, 1950, 1960, 1970, 1980, 1990, 2000, 2005, 2010, 2015, 2020, 2023, 2025, 2030, 2040],
            'Population': [10000, 20000, 50000, 59000, 183000, 276000, 473000, 862000, 1200000, 1837000, 2500000, 3411000, 3600000, 4000000, 4800000, 5800000],
            'Era': ['Pearling', 'Depression', 'Survival', 'Discovery', 'Federation', 'Build', 'Diversify', 'Boom', 'Super-Boom', 'Post-Crisis', 'Recovery', 'COVID', 'Growth', 'Now', 'Projection', '2040 Target']
        })
        fig_pop_det = go.Figure()
        fig_pop_det.add_trace(go.Scatter(
            x=pop_detailed['Year'], y=pop_detailed['Population'],
            mode='lines+markers+text',
            line=dict(color='#D4AF37', width=4),
            marker=dict(size=10, color='#0a0a0a', line=dict(color='#D4AF37', width=2)),
            text=pop_detailed['Era'],
            textposition='top center',
            textfont=dict(size=9, color='rgba(255,255,255,0.7)'),
            fill='tozeroy',
            fillcolor='rgba(212,175,55,0.08)',
            hovertemplate='<b>%{text}</b><br>Year: %{x}<br>Pop: %{y:,.0f}<extra></extra>'
        ))
        # Add projection line
        fig_pop_det.add_vline(x=2025, line_dash="dash", line_color="rgba(255,255,255,0.3)", 
                             annotation_text="Projection →", annotation_position="top")
        fig_pop_det.update_layout(**dark_layout("Population Trajectory: From Survival to Supremacy", 500))
        fig_pop_det.update_yaxes(title="Population", type="log")
        st.plotly_chart(fig_pop_det, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_pop2:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 20px;">Growth Multipliers</h4>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">1950 → 2025</span>
<span style="color: var(--gold); font-weight: 700;">80x</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 100%; height: 100%; background: linear-gradient(90deg, var(--gold-dark), var(--gold)); border-radius: 10px;"></div>
</div>
</div>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">Daily New Residents (2025)</span>
<span style="color: var(--gold); font-weight: 700;">~1,000</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 85%; height: 100%; background: linear-gradient(90deg, var(--accent-blue), #82B1FF); border-radius: 10px;"></div>
</div>
</div>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">2025 → 2040 Growth</span>
<span style="color: var(--gold); font-weight: 700;">+45%</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 45%; height: 100%; background: linear-gradient(90deg, var(--accent-purple), #E040FB); border-radius: 10px;"></div>
</div>
</div>

<div style="margin-bottom: 20px;">
<div style="display: flex; justify-content: space-between; margin-bottom: 5px;">
<span style="color: var(--text-secondary); font-size: 0.85rem;">Visitor Target 2040</span>
<span style="color: var(--gold); font-weight: 700;">25M/year</span>
</div>
<div style="background: rgba(255,255,255,0.05); border-radius: 10px; height: 8px;">
<div style="width: 60%; height: 100%; background: linear-gradient(90deg, var(--accent-green), #69F0AE); border-radius: 10px;"></div>
</div>
</div>

<hr style="border-color: var(--border-subtle); margin: 20px 0;">
<p style="color: var(--text-secondary); font-size: 0.85rem; line-height: 1.6;">
<b style="color: var(--gold);">Demographic Engine:</b> Dubai's population growth is driven not by natural increase but by 
<b>economic migration</b>. The 2040 plan allocates <b>1.7 billion sq. ft.</b> for economic activity and ensures 
<b>55%</b> of residents live within 800m of public transport.
</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # HNWI Migration + Talent
    col_talent1, col_talent2 = st.columns([1, 1])

    with col_talent1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        hnwi_data = pd.DataFrame({
            'City': ['Dubai', 'Singapore', 'Zurich', 'Geneva', 'New York', 'London', 'Sydney'],
            'Net_Inflow_2025': [9800, 3800, 2200, 1800, 1500, -1500, 1200],
            'Total_Millionaires': [72000, 45000, 38000, 32000, 65000, 58000, 42000]
        })
        fig_hnwi = go.Figure()
        colors_hnwi = ['#D4AF37' if x > 0 else '#FF1744' for x in hnwi_data['Net_Inflow_2025']]
        fig_hnwi.add_trace(go.Bar(
            x=hnwi_data['City'], y=hnwi_data['Net_Inflow_2025'],
            marker_color=colors_hnwi,
            text=hnwi_data['Net_Inflow_2025'], textposition='outside',
            textfont=dict(color='white', size=11)
        ))
        fig_hnwi.update_layout(**dark_layout("HNWI Net Inflow 2025: The Wealth Migration", 450))
        fig_hnwi.update_yaxes(title="Net Inflow (Millionaires)")
        st.plotly_chart(fig_hnwi, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_talent2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        talent_sectors = pd.DataFrame({
            'Sector': ['Technology', 'Finance', 'Healthcare', 'Education', 'Hospitality', 'Construction', 'Logistics'],
            'Talent_Growth_Pct_2024': [28, 18, 22, 12, 15, 10, 14],
            'Avg_Salary_AED_K': [35, 42, 32, 22, 18, 16, 20]
        })
        fig_talent = px.scatter(talent_sectors, x='Talent_Growth_Pct_2024', y='Avg_Salary_AED_K',
                               size='Talent_Growth_Pct_2024', color='Sector',
                               color_discrete_sequence=['#D4AF37', '#2979FF', '#00E676', '#FF9100', '#AA00FF', '#00BCD4', '#FF1744'],
                               hover_name='Sector', size_max=40)
        fig_talent.update_layout(**dark_layout("Talent Economics: Growth vs Compensation (2024)", 450))
        fig_talent.update_xaxes(title="YoY Talent Growth (%)")
        fig_talent.update_yaxes(title="Avg Monthly Salary (AED K)")
        st.plotly_chart(fig_talent, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 7: FUTURE HORIZONS ====================
elif selected_nav == "🔮 Future Horizons":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">🔮 Future Horizons</h2>
<p class="section-subtitle">D33, Dubai 2040, and the trillion-dirham targets reshaping global economics</p>
</div>
""", unsafe_allow_html=True)

    # D33 Targets
    st.markdown("""
<div style="background: linear-gradient(135deg, rgba(212,175,55,0.1), rgba(18,18,24,0.8)); border-radius: 24px; padding: 40px; border: 1px solid rgba(212,175,55,0.2); margin-bottom: 40px; text-align: center;">
<h2 style="color: var(--gold); font-family: 'Cinzel', serif; font-size: 2.5rem; margin-bottom: 10px;">DUBAI ECONOMIC AGENDA D33</h2>
<p style="color: var(--text-secondary); font-size: 1.1rem; max-width: 800px; margin: 0 auto 30px;">
The most ambitious economic transformation program in the region's history
</p>
<div class="metric-grid" style="max-width: 1000px; margin: 0 auto;">
<div class="metric-card" style="background: rgba(0,0,0,0.3);">
<span class="metric-icon">🎯</span>
<div class="metric-label">Economic Value Add (10yr)</div>
<div class="metric-value">AED 32T</div>
<div class="metric-delta">$8.71 Trillion</div>
</div>
<div class="metric-card" style="background: rgba(0,0,0,0.3);">
<span class="metric-icon">🌐</span>
<div class="metric-label">Foreign Trade Output</div>
<div class="metric-value">AED 25.6T</div>
<div class="metric-delta">Doubling current capacity</div>
</div>
<div class="metric-card" style="background: rgba(0,0,0,0.3);">
<span class="metric-icon">🏭</span>
<div class="metric-label">Greenfield FDI Projects</div>
<div class="metric-value">100,000+</div>
<div class="metric-delta">Annual trajectory target</div>
</div>
<div class="metric-card" style="background: rgba(0,0,0,0.3);">
<span class="metric-icon">🏆</span>
<div class="metric-label">Global City Ranking</div>
<div class="metric-value">Top 3</div>
<div class="metric-delta">Economic cities by 2033</div>
</div>
</div>
</div>
""", unsafe_allow_html=True)

    col_fut1, col_fut2 = st.columns([2, 1])

    with col_fut1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        # Gauge charts for 2040 targets
        fig_gauges = make_subplots(rows=2, cols=2, specs=[[{'type': 'indicator'}, {'type': 'indicator'}],
                                                           [{'type': 'indicator'}, {'type': 'indicator'}]],
                                   horizontal_spacing=0.1, vertical_spacing=0.2)

        fig_gauges.add_trace(go.Indicator(
            mode="gauge+number+delta",
            value=5.8,
            delta={'reference': 4.0, 'increasing': {'color': '#00E676'}},
            title={'text': "Population (M)", 'font': {'size': 14, 'color': '#D4AF37', 'family': 'Cinzel'}},
            gauge={'axis': {'range': [0, 8], 'tickcolor': '#D4AF37'},
                   'bar': {'color': '#D4AF37'},
                   'bgcolor': 'rgba(0,0,0,0)',
                   'borderwidth': 2, 'bordercolor': 'rgba(212,175,55,0.3)',
                   'steps': [{'range': [0, 4], 'color': 'rgba(212,175,55,0.05)'},
                            {'range': [4, 8], 'color': 'rgba(212,175,55,0.1)'}],
                   'threshold': {'line': {'color': 'red', 'width': 2}, 'thickness': 0.75, 'value': 5.8}}
        ), row=1, col=1)

        fig_gauges.add_trace(go.Indicator(
            mode="gauge+number+delta",
            value=25,
            delta={'reference': 16, 'increasing': {'color': '#00E676'}},
            title={'text': "Visitors (M/year)", 'font': {'size': 14, 'color': '#D4AF37', 'family': 'Cinzel'}},
            gauge={'axis': {'range': [0, 35], 'tickcolor': '#D4AF37'},
                   'bar': {'color': '#2979FF'},
                   'bgcolor': 'rgba(0,0,0,0)',
                   'borderwidth': 2, 'bordercolor': 'rgba(41,121,255,0.3)',
                   'steps': [{'range': [0, 16], 'color': 'rgba(41,121,255,0.05)'},
                            {'range': [16, 35], 'color': 'rgba(41,121,255,0.1)'}]}
        ), row=1, col=2)

        fig_gauges.add_trace(go.Indicator(
            mode="gauge+number+delta",
            value=602,
            delta={'reference': 429, 'increasing': {'color': '#00E676'}},
            title={'text': "ICD AUM ($B)", 'font': {'size': 14, 'color': '#D4AF37', 'family': 'Cinzel'}},
            gauge={'axis': {'range': [0, 800], 'tickcolor': '#D4AF37'},
                   'bar': {'color': '#AA00FF'},
                   'bgcolor': 'rgba(0,0,0,0)',
                   'borderwidth': 2, 'bordercolor': 'rgba(170,0,255,0.3)',
                   'steps': [{'range': [0, 429], 'color': 'rgba(170,0,255,0.05)'},
                            {'range': [429, 800], 'color': 'rgba(170,0,255,0.1)'}]}
        ), row=2, col=1)

        fig_gauges.add_trace(go.Indicator(
            mode="gauge+number+delta",
            value=1000,
            delta={'reference': 917, 'increasing': {'color': '#00E676'}},
            title={'text': "Real Estate (AED B)", 'font': {'size': 14, 'color': '#D4AF37', 'family': 'Cinzel'}},
            gauge={'axis': {'range': [0, 1200], 'tickcolor': '#D4AF37'},
                   'bar': {'color': '#00E676'},
                   'bgcolor': 'rgba(0,0,0,0)',
                   'borderwidth': 2, 'bordercolor': 'rgba(0,230,118,0.3)',
                   'steps': [{'range': [0, 917], 'color': 'rgba(0,230,118,0.05)'},
                            {'range': [917, 1200], 'color': 'rgba(0,230,118,0.1)'}]}
        ), row=2, col=2)

        fig_gauges.update_layout(**dark_layout("2040 Target Gauges: Progress to Supremacy", 550))
        st.plotly_chart(fig_gauges, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_fut2:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 20px;">2040 Urban Master Plan</h4>

<div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Land for Economic Activity</div>
<div style="color: var(--gold); font-size: 1.4rem; font-family: 'Cinzel', serif; font-weight: 700;">1.7B sq. ft.</div>
</div>

<div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Public Transport Access</div>
<div style="color: var(--gold); font-size: 1.4rem; font-family: 'Cinzel', serif; font-weight: 700;">55%</div>
<div style="color: var(--text-secondary); font-size: 0.8rem;">within 800m of transit</div>
</div>

<div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Nature Reserves</div>
<div style="color: var(--gold); font-size: 1.4rem; font-family: 'Cinzel', serif; font-weight: 700;">60%</div>
<div style="color: var(--text-secondary); font-size: 0.8rem;">of emirate's total land</div>
</div>

<div style="margin-bottom: 16px; padding-bottom: 16px; border-bottom: 1px solid var(--border-subtle);">
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Green Spaces</div>
<div style="color: var(--gold); font-size: 1.4rem; font-family: 'Cinzel', serif; font-weight: 700;">2x Current</div>
<div style="color: var(--text-secondary); font-size: 0.8rem;">recreational areas doubled</div>
</div>

<div>
<div style="color: var(--text-secondary); font-size: 0.8rem; text-transform: uppercase; letter-spacing: 1px;">Happiness Index Target</div>
<div style="color: var(--gold); font-size: 1.4rem; font-family: 'Cinzel', serif; font-weight: 700;">Top 10 Global</div>
</div>

<hr style="border-color: var(--border-subtle); margin: 20px 0;">
<p style="color: var(--text-secondary); font-size: 0.8rem; line-height: 1.6;">
<b style="color: var(--gold);">Sustainability:</b> Net Zero 2050. Additional <b>$54B</b> investment required (2% of GDP annually). 
Renewable energy tripled by 2030.
</p>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Green Energy + AI Future
    col_green, col_ai = st.columns(2)
    with col_green:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        green_data = pd.DataFrame({
            'Source': ['Solar (Al Dhafra)', 'Nuclear (Barakah)', 'Gas (current)', 'Green Hydrogen', 'Wind'],
            'Capacity_MW_2024': [2000, 2800, 12000, 0, 0],
            'Target_MW_2030': [10000, 5600, 8000, 2000, 500],
            'Investment_B': [15, 20, 0, 12, 3]
        })
        fig_green = go.Figure()
        fig_green.add_trace(go.Bar(name='2024 Capacity (MW)', x=green_data['Source'], y=green_data['Capacity_MW_2024'],
                                  marker_color='rgba(212,175,55,0.6)'))
        fig_green.add_trace(go.Bar(name='2030 Target (MW)', x=green_data['Source'], y=green_data['Target_MW_2030'],
                                  marker_color='rgba(0,230,118,0.8)'))
        fig_green.update_layout(barmode='group', **dark_layout("Energy Transition: The Green Investment Wave", 420))
        fig_green.update_yaxes(title="Megawatts (MW)")
        st.plotly_chart(fig_green, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_ai:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        ai_sectors = pd.DataFrame({
            'Initiative': ['AI Gov Services', 'Blockchain Adoption', 'Web3/VARA', 'Smart City', 'Autonomous Transport', 'Digital Dirham'],
            'Maturity': [85, 70, 65, 90, 45, 55],
            'Investment_AED_B': [8, 5, 4, 12, 3, 2]
        })
        fig_ai = px.bar(ai_sectors, x='Initiative', y='Maturity', color='Investment_AED_B',
                       color_continuous_scale=['#1a1a2e', '#AA00FF'],
                       text='Maturity', labels={'Maturity': 'Maturity Score (0-100)'})
        fig_ai.update_layout(**dark_layout("Digital Dubai: AI & Blockchain Maturity (2026)", 420))
        fig_ai.update_traces(textposition='outside', textfont=dict(color='white'))
        st.plotly_chart(fig_ai, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

# ==================== TAB 8: GLOBAL SUPREMACY ====================
elif selected_nav == "🌍 Global Supremacy":
    st.markdown("""
<div class="section-header">
<h2 class="section-title">🌍 Global Supremacy</h2>
<p class="section-subtitle">Comparative rankings, peer analysis, and Dubai's position in the world order</p>
</div>
""", unsafe_allow_html=True)

    # Rankings Table
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    rankings_df = pd.DataFrame({
        'Metric': [
            'Greenfield FDI Capital (Global)',
            'Greenfield FDI Capital (MEA)',
            'AIT FDI Projects (Global)',
            'E-commerce FDI Jobs (Global)',
            'FinTech FDI Jobs (Global)',
            'FDI Job Creation (Global)',
            'HNWI Net Inflow (Global)',
            'Real Estate Transparency (MEA)',
            'Logistics Performance (Global)',
            'Tourism Competitiveness (Global)',
            'Ease of Doing Business (Global)',
            'Safety Index (Global)'
        ],
        'Dubai_Rank_2024': [4, 1, 1, 1, 1, 4, 1, 1, 3, 5, 16, 2],
        'Peer_City': ['Phoenix', 'Singapore', 'Singapore', 'London', 'Singapore', 'Phoenix', 'Singapore', 'Riyadh', 'Singapore', 'Paris', 'New Zealand', 'Doha'],
        'Peer_Rank': [1, 2, 2, 3, 2, 1, 2, 3, 1, 2, 1, 3],
        'Trend': ['↑', '↑', '↑', '↑', '↑', '↑', '↑', '→', '→', '↑', '↑', '→']
    })

    fig_rank = go.Figure(data=[go.Table(
        header=dict(
            values=['<b>Metric</b>', '<b>Dubai Rank</b>', '<b>Peer City</b>', '<b>Peer Rank</b>', '<b>Trend</b>'],
            fill_color='rgba(212,175,55,0.2)',
            align='left',
            font=dict(color='#D4AF37', size=13, family='Cinzel'),
            line_color='rgba(212,175,55,0.3)',
            height=40
        ),
        cells=dict(
            values=[rankings_df['Metric'], rankings_df['Dubai_Rank_2024'], rankings_df['Peer_City'], rankings_df['Peer_Rank'], rankings_df['Trend']],
            fill_color=['rgba(18,18,24,0.8)', 'rgba(212,175,55,0.05)', 'rgba(18,18,24,0.8)', 'rgba(18,18,24,0.8)', 'rgba(0,230,118,0.1)'],
            align='left',
            font=dict(color=['#e0e0e0', '#D4AF37', '#a0a0b0', '#a0a0b0', '#00E676'], size=12),
            line_color='rgba(212,175,55,0.1)',
            height=35
        )
    )])
    fig_rank.update_layout(**dark_layout("Dubai vs The World: Comprehensive Rankings (2024-2025)", 600))
    st.plotly_chart(fig_rank, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Comparative Scatter: FDI Intensity vs GDP per Capita
    col_comp1, col_comp2 = st.columns([2, 1])

    with col_comp1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        cities = pd.DataFrame({
            'City': ['Dubai', 'Singapore', 'Hong Kong', 'London', 'New York', 'Zurich', 'Geneva', 'Riyadh', 'Doha', 'Abu Dhabi'],
            'FDI_Stock_Pct_GDP': [52, 185, 380, 58, 45, 120, 200, 35, 48, 42],
            'GDP_Per_Capita_K': [75, 80, 50, 65, 85, 105, 95, 32, 72, 78],
            'Population_M': [4.0, 5.9, 7.5, 9.0, 8.5, 0.45, 0.5, 7.8, 0.7, 2.9],
            'Region': ['MEA', 'Asia', 'Asia', 'Europe', 'N. America', 'Europe', 'Europe', 'MEA', 'MEA', 'MEA']
        })
        fig_comp = px.scatter(cities, x='GDP_Per_Capita_K', y='FDI_Stock_Pct_GDP', size='Population_M',
                             color='Region', hover_name='City', size_max=50,
                             color_discrete_map={'MEA': '#D4AF37', 'Asia': '#00E676', 'Europe': '#2979FF', 'N. America': '#AA00FF'})
        fig_comp.update_layout(**dark_layout("FDI Intensity vs Economic Development: Global Peer Comparison", 480))
        fig_comp.update_xaxes(title="GDP Per Capita ($K)")
        fig_comp.update_yaxes(title="FDI Stock (% of GDP)")
        fig_comp.update_traces(marker=dict(line=dict(color='white', width=1)))
        st.plotly_chart(fig_comp, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col_comp2:
        st.markdown("""
<div style="background: var(--bg-card); border-radius: 20px; padding: 24px; border: 1px solid var(--border-subtle); height: 100%;">
<h4 style="color: var(--gold); font-family: 'Cinzel', serif; margin-bottom: 20px;">Competitive Advantages</h4>

<div style="margin-bottom: 16px;">
<div style="color: var(--gold-light); font-weight: 700; font-size: 0.95rem; margin-bottom: 4px;">Zero Income Tax</div>
<div style="color: var(--text-secondary); font-size: 0.85rem;">No personal or corporate income tax for most sectors. 9% corporate only for large multinationals (2023+).</div>
</div>

<div style="margin-bottom: 16px;">
<div style="color: var(--gold-light); font-weight: 700; font-size: 0.95rem; margin-bottom: 4px;">100% Foreign Ownership</div>
<div style="color: var(--text-secondary); font-size: 0.85rem;">Across mainland and 40+ free zones. Full profit repatriation. No currency restrictions.</div>
</div>

<div style="margin-bottom: 16px;">
<div style="color: var(--gold-light); font-weight: 700; font-size: 0.95rem; margin-bottom: 4px;">Geographic Arbitrage</div>
<div style="color: var(--text-secondary); font-size: 0.85rem;">4-hour flight radius covers 2/3 of world population. Bridge between London and Singapore time zones.</div>
</div>

<div style="margin-bottom: 16px;">
<div style="color: var(--gold-light); font-weight: 700; font-size: 0.95rem; margin-bottom: 4px;">Regulatory Velocity</div>
<div style="color: var(--text-secondary); font-size: 0.85rem;">DIFC common-law courts. VARA crypto framework. Tokenized property platforms. AI governance first-mover.</div>
</div>

<div>
<div style="color: var(--gold-light); font-weight: 700; font-size: 0.95rem; margin-bottom: 4px;">Safe Haven Status</div>
<div style="color: var(--text-secondary); font-size: 0.85rem;">AA credit rating maintained during regional conflict. Political stability. Neutrality in geopolitics.</div>
</div>
</div>
""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Credit Rating History
    st.markdown('<div class="chart-box">', unsafe_allow_html=True)
    credit_data = pd.DataFrame({
        'Year': [2010, 2012, 2014, 2016, 2018, 2020, 2022, 2024, 2025, 2026],
        'S_P': ['A', 'A', 'A+', 'AA-', 'AA-', 'AA-', 'AA-', 'AA', 'AA', 'AA'],
        'Moody': ['A1', 'A1', 'A1', 'Aa2', 'Aa2', 'Aa2', 'Aa2', 'Aa2', 'Aa2', 'Aa2'],
        'Fitch': ['A+', 'A+', 'AA-', 'AA-', 'AA-', 'AA-', 'AA-', 'AA', 'AA', 'AA']
    })
    rating_map = {'A': 1, 'A+': 2, 'A1': 2, 'AA-': 3, 'Aa2': 3, 'AA': 4}
    credit_data['S_P_Num'] = credit_data['S_P'].map(rating_map)
    credit_data['Moody_Num'] = credit_data['Moody'].map(rating_map)
    credit_data['Fitch_Num'] = credit_data['Fitch'].map(rating_map)

    fig_credit = go.Figure()
    fig_credit.add_trace(go.Scatter(x=credit_data['Year'], y=credit_data['S_P_Num'], mode='lines+markers',
                                   name='S&P', line=dict(color='#D4AF37', width=3), marker=dict(size=10)))
    fig_credit.add_trace(go.Scatter(x=credit_data['Year'], y=credit_data['Moody_Num'], mode='lines+markers',
                                   name="Moody's", line=dict(color='#2979FF', width=3), marker=dict(size=10)))
    fig_credit.add_trace(go.Scatter(x=credit_data['Year'], y=credit_data['Fitch_Num'], mode='lines+markers',
                                   name='Fitch', line=dict(color='#00E676', width=3), marker=dict(size=10)))
    fig_credit.update_layout(**dark_layout("Credit Rating Trajectory: The Trust Premium", 420))
    fig_credit.update_yaxes(tickvals=[1, 2, 3, 4], ticktext=['A', 'A+ / A1', 'AA- / Aa2', 'AA'], title="Rating Level")
    st.plotly_chart(fig_credit, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ==================== FOOTER ====================
st.markdown("<hr class='gold-divider'>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; padding: 40px 20px; color: var(--text-secondary);">
<p style="font-family: 'Cinzel', serif; color: var(--gold); font-size: 1.2rem; margin-bottom: 10px;">THE WEALTH OF DUBAI</p>
<p style="font-size: 0.9rem; max-width: 700px; margin: 0 auto; line-height: 1.6;">
From the pearl divers of the Arabian Gulf to the sovereign wealth engines of the 21st century — 
an interactive data odyssey through 8,000 years of economic evolution.
</p>
<p style="font-size: 0.8rem; margin-top: 20px; opacity: 0.6;">
Data Sources: Dubai Department of Economy & Tourism (DET), Investment Corporation of Dubai (ICD), Dubai Land Department (DLD), 
fDi Markets, S&P Global, Henley & Partners, IMF, World Bank, UAE Central Bank. Compiled May 2026.
</p>
<p style="font-size: 0.75rem; margin-top: 15px; opacity: 0.4;">
Built with Streamlit & Plotly · Designed for the future of data storytelling
</p>
</div>
""", unsafe_allow_html=True)