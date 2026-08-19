"""
AgriMatrix AI — Farmgate to Corporate Direct Linkage
Smart India Hackathon 2026 | High-fidelity interactive prototype

Run:
    pip install streamlit pandas plotly numpy
    streamlit run app.py

No API keys, no external CSVs. All data is mocked in-script.
"""

import time
from datetime import datetime, timedelta

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

# ----------------------------------------------------------------------------
# PAGE CONFIG
# ----------------------------------------------------------------------------
st.set_page_config(
    page_title="AgriMatrix AI",
    page_icon="🌾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------------
# GLOBAL STYLING
# Palette: deep field green (#14532D), harvest gold (#F2A900), onion red (#B5443C),
# slate ink (#1F2933), paper (#F7F8F5), WhatsApp green (#25D366 / #DCF8C6).
# ----------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
    /* ---------- Base ---------- */
    .stApp { background-color: #F7F8F5; }
    .block-container { padding-top: 2.2rem; padding-bottom: 3rem; }

    /* ---------- Hero ---------- */
    .hero {
        background: linear-gradient(120deg, #14532D 0%, #1E7A45 55%, #2E9E5B 100%);
        border-radius: 20px;
        padding: 34px 38px;
        color: #FFFFFF;
        box-shadow: 0 10px 30px rgba(20, 83, 45, 0.22);
        margin-bottom: 26px;
    }
    .hero h1 {
        font-size: 2.35rem; font-weight: 800; line-height: 1.15;
        margin: 0 0 10px 0; color: #FFFFFF; letter-spacing: -0.5px;
    }
    .hero p { font-size: 1.03rem; margin: 0; color: #E3F2E8; max-width: 850px; }
    .hero .eyebrow {
        display: inline-block; font-size: 0.72rem; letter-spacing: 2.4px;
        text-transform: uppercase; font-weight: 700; color: #F2A900;
        margin-bottom: 12px;
    }

    /* ---------- Metric cards ---------- */
    .metric-card {
        background: #FFFFFF;
        border: 1px solid #E7EAE3;
        border-radius: 16px;
        padding: 20px 22px;
        box-shadow: 0 4px 18px rgba(31, 41, 51, 0.06);
        height: 100%;
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .metric-card:hover {
        transform: translateY(-3px);
        box-shadow: 0 10px 26px rgba(31, 41, 51, 0.10);
    }
    .metric-card .label {
        font-size: 0.78rem; text-transform: uppercase; letter-spacing: 1.1px;
        color: #6B7280; font-weight: 700; margin-bottom: 8px;
    }
    .metric-card .value {
        font-size: 1.95rem; font-weight: 800; color: #1F2933; line-height: 1.1;
    }
    .metric-card .delta { font-size: 0.86rem; font-weight: 600; margin-top: 6px; }
    .up   { color: #1E7A45; }
    .down { color: #B5443C; }
    .neutral { color: #8A6D00; }

    /* ---------- Generic panel ---------- */
    .panel {
        background: #FFFFFF; border: 1px solid #E7EAE3; border-radius: 16px;
        padding: 22px 24px; box-shadow: 0 4px 18px rgba(31, 41, 51, 0.05);
        margin-bottom: 18px;
    }
    .panel h4 { margin: 0 0 6px 0; color: #14532D; font-weight: 800; }
    .panel .sub { color: #6B7280; font-size: 0.9rem; margin: 0; }

    /* ---------- RFQ card ---------- */
    .rfq-card {
        background: #FFFFFF; border-left: 6px solid #F2A900;
        border-radius: 14px; padding: 20px 24px;
        box-shadow: 0 4px 18px rgba(31, 41, 51, 0.07);
    }
    .rfq-card .buyer { font-size: 1.15rem; font-weight: 800; color: #1F2933; }
    .rfq-card .terms { color: #4B5563; margin-top: 6px; font-size: 0.95rem; }
    .badge {
        display: inline-block; padding: 4px 12px; border-radius: 999px;
        font-size: 0.72rem; font-weight: 800; letter-spacing: 0.6px;
        text-transform: uppercase;
    }
    .badge-live { background: #E3F5E9; color: #14532D; }
    .badge-grade { background: #FFF3D6; color: #8A6D00; }

    /* ---------- Image drop placeholder ---------- */
    .img-slot {
        border: 2px dashed #C4CDBE; border-radius: 14px; background: #FBFCF9;
        height: 210px; display: flex; flex-direction: column;
        align-items: center; justify-content: center; color: #7C8977;
        font-size: 0.92rem; text-align: center;
    }
    .img-slot .glyph { font-size: 2.4rem; margin-bottom: 8px; }

    /* ---------- AGMARK certificate ---------- */
    .cert {
        background: #FFFFFF; border: 1.5px solid #14532D; border-radius: 14px;
        padding: 20px 22px; box-shadow: 0 4px 18px rgba(20, 83, 45, 0.10);
    }
    .cert .cert-head {
        font-size: 0.74rem; letter-spacing: 2px; text-transform: uppercase;
        color: #14532D; font-weight: 800; border-bottom: 1px solid #E7EAE3;
        padding-bottom: 8px; margin-bottom: 12px;
    }
    .cert-row {
        display: flex; justify-content: space-between; padding: 7px 0;
        border-bottom: 1px dotted #E7EAE3; font-size: 0.94rem;
    }
    .cert-row span:first-child { color: #6B7280; }
    .cert-row span:last-child { font-weight: 700; color: #1F2933; }

    /* ---------- Chat (WhatsApp styling) ---------- */
    .chat-shell {
        background: #ECE5DD; border-radius: 18px; padding: 18px 16px 8px 16px;
        border: 1px solid #DAD3CA; box-shadow: inset 0 2px 10px rgba(0,0,0,0.05);
    }
    .chat-topbar {
        background: #075E54; color: #FFFFFF; border-radius: 14px 14px 0 0;
        padding: 12px 18px; font-weight: 700; display: flex; align-items: center;
        gap: 10px; margin-bottom: 0;
    }
    .chat-topbar .status { font-size: 0.76rem; font-weight: 500; color: #B7E0D8; }
    .bubble-user, .bubble-bot {
        padding: 10px 14px; border-radius: 12px; margin: 8px 0;
        max-width: 78%; font-size: 0.95rem; line-height: 1.45;
        box-shadow: 0 1px 2px rgba(0,0,0,0.10); word-wrap: break-word;
    }
    .bubble-user { background: #DCF8C6; margin-left: auto; border-top-right-radius: 3px; }
    .bubble-bot  { background: #FFFFFF; margin-right: auto; border-top-left-radius: 3px; }
    .bubble-time { display: block; font-size: 0.68rem; color: #7A8B85; text-align: right; margin-top: 4px; }

    /* ---------- Buttons ---------- */
    .stButton > button {
        background: #14532D; color: #FFFFFF; border: none; border-radius: 10px;
        padding: 0.6rem 1.2rem; font-weight: 700; transition: background 0.15s ease;
    }
    .stButton > button:hover { background: #1E7A45; color: #FFFFFF; }
    .stButton > button:focus-visible { outline: 3px solid #F2A900; outline-offset: 2px; }

    /* ---------- Progress bar ---------- */
    .stProgress > div > div > div > div { background-color: #F2A900; }

    /* ---------- Tabs ---------- */
    .stTabs [data-baseweb="tab-list"] { gap: 6px; }
    .stTabs [data-baseweb="tab"] {
        background: #FFFFFF; border: 1px solid #E7EAE3; border-radius: 10px 10px 0 0;
        padding: 10px 18px; font-weight: 600;
    }
    .stTabs [aria-selected="true"] { background: #14532D !important; color: #FFFFFF !important; }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ----------------------------------------------------------------------------
# SESSION STATE
# ----------------------------------------------------------------------------
for key, default in {
    "freight_booked": False,   # Tab 2 — shared truck booking
    "escrow_locked": False,    # Tab 3 — corporate escrow
    "chat_log": [],            # Tab 5 — list of (role, text) tuples
    "chat_started": False,     # Tab 5 — scripted flow has run
    "contract_accepted": False # Tab 5 — farmer accepted ITC contract
}.items():
    if key not in st.session_state:
        st.session_state[key] = default

# ----------------------------------------------------------------------------
# MOCK DATA GENERATORS
# ----------------------------------------------------------------------------
RNG = np.random.default_rng(seed=42)  # deterministic demo, identical on every rerun


@st.cache_data
def live_national_prices() -> pd.DataFrame:
    """Mock spot prices across four benchmark mandis (₹ per quintal)."""
    return pd.DataFrame(
        {
            "Commodity": ["Onion (Nashik Red)", "Tomato (Hybrid)", "Potato (Jyoti)"],
            "Nashik / Local (₹/Q)": [2200, 1450, 1180],
            "Delhi Azadpur (₹/Q)": [3400, 2260, 1690],
            "Bengaluru Yeshwanthpur (₹/Q)": [3120, 2480, 1540],
            "AgriMatrix Corporate Bid (₹/Q)": [2850, 1980, 1420],
            "24h Change": ["▲ 3.4%", "▼ 1.9%", "▲ 0.7%"],
        }
    )


@st.cache_data
def nrfp_options() -> pd.DataFrame:
    """
    Net Realizable Farmgate Price for Ramesh's 10 quintals of Nashik Red Onion.
    Core logic:  Net Profit = Gross Price - (Freight + Spoilage + Fees)
    """
    return pd.DataFrame(
        [
            {
                "Option": "A · Local Trader (Lasalgaon)",
                "Gross Price (₹)": 22000,
                "Freight (₹)": 0,
                "Spoilage (₹)": 0,
                "Fees / Commission (₹)": 200,
                "Total Deductions (₹)": 200,
                "Net Realizable (₹)": 21800,
                "Payment Cycle": "Same day, cash",
            },
            {
                "Option": "B · Delhi Azadpur Mandi",
                "Gross Price (₹)": 34000,
                "Freight (₹)": 9200,
                "Spoilage (₹)": 2720,   # 8% transit loss on gross
                "Fees / Commission (₹)": 1000,
                "Total Deductions (₹)": 12920,
                "Net Realizable (₹)": 21080,
                "Payment Cycle": "14–21 days, arhtiya credit",
            },
            {
                "Option": "C · AgriMatrix FPO Hub (ITC)",
                "Gross Price (₹)": 28500,
                "Freight (₹)": 1450,    # pooled truck, 30 km
                "Spoilage (₹)": 570,    # 2% cold-chain loss
                "Fees / Commission (₹)": 280,
                "Total Deductions (₹)": 2300,
                "Net Realizable (₹)": 26200,
                "Payment Cycle": "T+1 via escrow → UPI",
            },
        ]
    )


@st.cache_data
def onion_price_series():
    """30 days of history + 15 days of P10/P50/P90 forecast for Nashik onion."""
    today = datetime.now().date()
    hist_dates = pd.date_range(end=today, periods=30, freq="D")

    # Mildly upward-drifting history with mean reversion and seasonal wobble.
    base = 2380.0
    drift = np.linspace(0, 190, 30)
    wobble = 70 * np.sin(np.linspace(0, 3.1 * np.pi, 30))
    noise = RNG.normal(0, 42, 30)
    hist_price = base + drift + wobble + noise

    # Forecast: continues the drift, widening uncertainty cone.
    fut_dates = pd.date_range(start=today + timedelta(days=1), periods=15, freq="D")
    last = hist_price[-1]
    p50 = last + np.linspace(20, 300, 15) + 25 * np.sin(np.linspace(0, 1.6 * np.pi, 15))
    spread = np.linspace(45, 340, 15)          # uncertainty grows with horizon
    p10 = p50 - spread
    p90 = p50 + spread * 1.12                  # slight upside skew (festival demand)

    return hist_dates, hist_price, fut_dates, p10, p50, p90


# ----------------------------------------------------------------------------
# SMALL RENDER HELPERS
# ----------------------------------------------------------------------------
def metric_card(label: str, value: str, delta: str, tone: str = "up") -> str:
    return f"""
    <div class="metric-card">
        <div class="label">{label}</div>
        <div class="value">{value}</div>
        <div class="delta {tone}">{delta}</div>
    </div>
    """


def bubble(role: str, text: str, stamp: str) -> str:
    css = "bubble-user" if role == "user" else "bubble-bot"
    return f'<div class="{css}">{text}<span class="bubble-time">{stamp}</span></div>'


# ----------------------------------------------------------------------------
# TABS
# ----------------------------------------------------------------------------
tab_home, tab_farmer, tab_buyer, tab_analytics, tab_ctc = st.tabs(
    ["🏠 Home", "🌾 Farmer Hub", "🏢 Buyer Hub", "📈 Analytics", "💬 Chat-to-Cash (CTC)"]
)

# ============================================================================
# TAB 1 — HOME & OVERVIEW
# ============================================================================
with tab_home:
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">Smart India Hackathon 2026 · Agriculture & Market Linkage</div>
            <h1>AgriMatrix AI: Farmgate to Corporate Direct Linkage</h1>
            <p>One decision layer between 12 crore smallholders and institutional buyers.
            We price the <b>net</b> rupee that reaches the farmer — after freight, spoilage and
            commission — then pool logistics and settle through escrow so the money actually lands.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        st.markdown(
            metric_card("Net Profit Uplift", "+24.6%", "▲ vs. local trader baseline", "up"),
            unsafe_allow_html=True,
        )
    with c2:
        st.markdown(
            metric_card("Spoilage Reduction", "−21.8%", "▼ shorter first-mile, cold pooling", "down"),
            unsafe_allow_html=True,
        )
    with c3:
        st.markdown(
            metric_card("Freight Savings via Pooling", "−41.2%", "▼ 14 farmers per shared truck", "down"),
            unsafe_allow_html=True,
        )
    with c4:
        st.markdown(
            metric_card("Escrow Locked Volume", "₹14.8 Cr", "● 1,204 live contracts", "neutral"),
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown("#### Live national prices")
    st.caption("Simulated feed · refreshed every 15 min from Agmarknet + corporate bid book")
    st.dataframe(live_national_prices(), use_container_width=True, hide_index=True)

    st.markdown(
        """
        <div class="panel">
            <h4>How the platform works</h4>
            <p class="sub">
            <b>1. Sense</b> — price, freight and spoilage signals per mandi and per corporate hub. &nbsp;
            <b>2. Solve</b> — the NRFP engine ranks every route by the rupee that survives to the farmgate. &nbsp;
            <b>3. Settle</b> — CV-graded lots, pooled trucks, escrow-locked payment released to UPI on delivery.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ============================================================================
# TAB 2 — FARMER HUB (NRFP CALCULATOR)
# ============================================================================
with tab_farmer:
    st.markdown("### 🌾 Farmer Hub — Ramesh Pawar, Nashik")
    st.caption("Lot: 10 Quintals · Nashik Red Onion · Harvested 3 days ago · FPO: Lasalgaon Krishi Sangh")

    left, right = st.columns([1, 1])
    with left:
        st.markdown(
            metric_card("Best Net Realizable Price", "₹26,200", "▲ ₹4,400 more than the local trader", "up"),
            unsafe_allow_html=True,
        )
    with right:
        st.markdown(
            metric_card("Per Quintal Realisation", "₹2,620 / Q", "▲ vs ₹2,180 local · ₹2,108 Delhi", "up"),
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown("#### Net Realizable Farmgate Price (NRFP) Calculator")
    st.caption("Net Profit  =  Gross Price − ( Freight + Spoilage + Fees )")

    df_nrfp = nrfp_options()

    def highlight_winner(row):
        """Paint the winning route green across the full row."""
        if "AgriMatrix" in row["Option"]:
            return ["background-color: #D9F2E1; color: #14532D; font-weight: 700"] * len(row)
        return [""] * len(row)

    money_cols = [c for c in df_nrfp.columns if "₹" in c]
    styled = (
        df_nrfp.style.apply(highlight_winner, axis=1)
        .format({c: "₹{:,.0f}" for c in money_cols})
    )
    st.dataframe(styled, use_container_width=True, hide_index=True)

    st.success(
        "**Recommendation — Option C.** The Delhi mandi shows the highest gross price (₹34,000) "
        "but ₹12,920 disappears into freight, 8% transit spoilage and commission. "
        "The FPO hub route keeps **₹26,200** in Ramesh's hands and pays on T+1."
    )

    st.write("")
    st.markdown("#### Dynamic FPO truck pooling")

    pool_col, action_col = st.columns([2, 1])
    with pool_col:
        st.markdown("**Route:** Lasalgaon → ITC Collection Hub, Nashik (30 km) · Departs today, 6:00 PM")
        st.progress(85, text="Truck 85% full — 11 of 13 lots confirmed")
        st.caption("Your 10 Q fills the remaining capacity. Pooled cost: ₹145/Q vs ₹920/Q solo hire.")
    with action_col:
        st.write("")
        if st.session_state.freight_booked:
            st.success("🚚 Seat booked — Truck MH-15-AB-4471")
            st.caption("Pickup slot: 5:30 PM at Lasalgaon collection point")
        else:
            if st.button("Book shared freight", use_container_width=True, key="book_freight"):
                st.session_state.freight_booked = True
                st.rerun()

# ============================================================================
# TAB 3 — BUYER HUB
# ============================================================================
with tab_buyer:
    st.markdown("### 🏢 Institutional Procurement Dashboard")
    st.caption("Signed in as: Sourcing Desk · ITC Ltd Agri Business Division")

    b1, b2, b3, b4 = st.columns(4)
    with b1:
        st.markdown(metric_card("Open RFQs", "7", "● 3 closing today", "neutral"), unsafe_allow_html=True)
    with b2:
        st.markdown(metric_card("Committed Volume", "1,840 Q", "▲ 12% week on week", "up"), unsafe_allow_html=True)
    with b3:
        st.markdown(metric_card("Avg. Landed Cost", "₹2,912 / Q", "▼ 6.1% vs mandi route", "down"), unsafe_allow_html=True)
        # Corporate saving comes from cutting two intermediary layers, not from squeezing the farmer.
    with b4:
        st.markdown(metric_card("Rejection Rate", "1.4%", "▼ CV pre-grading at source", "down"), unsafe_allow_html=True)

    st.write("")
    st.markdown(
        """
        <div class="rfq-card">
            <span class="badge badge-live">Active RFQ · closes in 4h 12m</span>
            <div class="buyer" style="margin-top:10px;">ITC Ltd requires 100 Quintals of Nashik Onions at ₹2,850/Q</div>
            <div class="terms">
                RFQ-2026-0417 &nbsp;·&nbsp; Grade A or better &nbsp;·&nbsp; Delivery: ITC Collection Hub, Nashik &nbsp;·&nbsp;
                Window: 48 hours &nbsp;·&nbsp; Payment: escrow release T+1 to farmer UPI &nbsp;·&nbsp;
                Filled: <b>62 / 100 Q</b> across 7 FPO lots
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    st.markdown("#### Computer Vision Quality Desk")
    st.caption("Upload a crop image to run grading, or view the last processed lot below.")

    img_col, cert_col = st.columns([1, 1])

    with img_col:
        uploaded = st.file_uploader(
            "Lot image (JPG / PNG)", type=["jpg", "jpeg", "png"], label_visibility="collapsed"
        )
        if uploaded is not None:
            st.image(uploaded, caption="Lot #NSK-4471 · captured at Lasalgaon collection point",
                     use_container_width=True)
        else:
            st.markdown(
                """
                <div class="img-slot">
                    <div class="glyph">🧅</div>
                    <div><b>Drop an onion lot image here</b></div>
                    <div style="font-size:0.82rem; margin-top:4px;">
                        Demo mode is showing pre-computed results for Lot #NSK-4471
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        st.caption("Model: AgriMatrix-Vision v2.1 · 1,240 ms inference · runs on the FPO operator's phone")

    with cert_col:
        st.markdown(
            """
            <div class="cert">
                <div class="cert-head">AGMARK Grading Certificate · Auto-generated</div>
                <div class="cert-row"><span>Lot ID</span><span>NSK-4471</span></div>
                <div class="cert-row"><span>Commodity</span><span>Onion · Nashik Red</span></div>
                <div class="cert-row"><span>Assigned Grade</span><span>Grade A</span></div>
                <div class="cert-row"><span>Size Uniformity</span><span>92%</span></div>
                <div class="cert-row"><span>Rot / Black Mould</span><span>0% detected</span></div>
                <div class="cert-row"><span>Moisture Index</span><span>Within spec (11.4%)</span></div>
                <div class="cert-row"><span>Model Confidence</span><span>0.94</span></div>
                <div class="cert-row"><span>Verified By</span><span>AgriMatrix-Vision v2.1 + FPO operator</span></div>
                <div style="margin-top:14px;">
                    <span class="badge badge-grade">Accepted for RFQ-2026-0417</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    if st.session_state.escrow_locked:
        st.success(
            "✅ **Escrow locked.** ₹2,85,000 held against RFQ-2026-0417. "
            "Digital contract AGM-CTR-2026-0417 generated and signed by both parties."
        )
        st.caption("Release trigger: gate-in weighbridge confirmation at ITC Collection Hub, Nashik.")
    else:
        if st.button("🔒 Lock escrow & generate digital contract", use_container_width=True, key="lock_escrow"):
            with st.spinner("Locking funds and drafting contract…"):
                time.sleep(1.0)
            st.session_state.escrow_locked = True
            st.rerun()

# ============================================================================
# TAB 4 — ANALYTICS & PRICE FORECASTING
# ============================================================================
with tab_analytics:
    st.markdown("### 📈 Price Forecasting — Nashik Red Onion")
    st.caption("30 days observed · 15 days forecast · P50 expected price with P10–P90 confidence band")

    hist_dates, hist_price, fut_dates, p10, p50, p90 = onion_price_series()

    # Stitch the last observed point onto the forecast so the lines meet cleanly.
    join_date = [hist_dates[-1]]
    fc_dates = list(join_date) + list(fut_dates)
    fc_p50 = np.concatenate(([hist_price[-1]], p50))
    fc_p10 = np.concatenate(([hist_price[-1]], p10))
    fc_p90 = np.concatenate(([hist_price[-1]], p90))

    fig = go.Figure()

    # Upper bound (invisible line) then lower bound filled up to it => shaded cone.
    fig.add_trace(go.Scatter(
        x=fc_dates, y=fc_p90, mode="lines", line=dict(width=0),
        hoverinfo="skip", showlegend=False, name="P90",
    ))
    fig.add_trace(go.Scatter(
        x=fc_dates, y=fc_p10, mode="lines", line=dict(width=0),
        fill="tonexty", fillcolor="rgba(46, 158, 91, 0.20)",
        name="P10 – P90 confidence band", hoverinfo="skip",
    ))

    fig.add_trace(go.Scatter(
        x=hist_dates, y=hist_price, mode="lines",
        line=dict(color="#1F2933", width=2.6), name="Observed price",
        hovertemplate="%{x|%d %b}<br>₹%{y:,.0f}/Q<extra></extra>",
    ))
    fig.add_trace(go.Scatter(
        x=fc_dates, y=fc_p50, mode="lines",
        line=dict(color="#14532D", width=3), name="Forecast (P50)",
        hovertemplate="%{x|%d %b}<br>₹%{y:,.0f}/Q<extra></extra>",
    ))

    # Marker for "today" — where observation stops and forecast begins.
    fig.add_vline(x=hist_dates[-1], line_width=1.5, line_dash="dot", line_color="#B5443C")
    fig.add_annotation(x=hist_dates[-1], y=max(p90) * 1.01, text="Today",
                       showarrow=False, font=dict(color="#B5443C", size=12), yanchor="bottom")

    # Current corporate bid reference line.
    fig.add_hline(y=2850, line_width=1.2, line_dash="dash", line_color="#F2A900")
    fig.add_annotation(x=fc_dates[-1], y=2850, text="ITC bid ₹2,850/Q",
                       showarrow=False, font=dict(color="#8A6D00", size=11),
                       yanchor="bottom", xanchor="right")

    fig.update_layout(
        height=520,
        plot_bgcolor="#FFFFFF", paper_bgcolor="#FFFFFF",
        margin=dict(l=20, r=20, t=30, b=20),
        hovermode="x unified",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0),
        xaxis=dict(title="", showgrid=True, gridcolor="#EFF1EC"),
        yaxis=dict(title="₹ per Quintal", showgrid=True, gridcolor="#EFF1EC"),
        font=dict(color="#1F2933"),
    )
    st.plotly_chart(fig, use_container_width=True)

    a1, a2, a3 = st.columns(3)
    with a1:
        st.markdown(metric_card("15-day P50 Forecast", f"₹{p50[-1]:,.0f} / Q",
                                "▲ expected rise into festival demand", "up"), unsafe_allow_html=True)
    with a2:
        st.markdown(metric_card("Downside (P10)", f"₹{p10[-1]:,.0f} / Q",
                                "▼ arrival glut scenario", "down"), unsafe_allow_html=True)
    with a3:
        st.markdown(metric_card("Upside (P90)", f"₹{p90[-1]:,.0f} / Q",
                                "▲ export window reopening", "up"), unsafe_allow_html=True)

    st.markdown(
        """
        <div class="panel">
            <h4>Reading this chart</h4>
            <p class="sub">The band widens with the horizon because uncertainty compounds — a 3-day call is
            far tighter than a 15-day one. We surface the interval rather than a single number so a farmer
            can decide whether to sell now or hold, instead of trusting a point estimate that hides its own risk.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ============================================================================
# TAB 5 — CHAT-TO-CASH (CTC) AI BOT
# ============================================================================
with tab_ctc:
    st.markdown("### 💬 Chat-to-Cash — WhatsApp assistant")
    st.caption("Works in Hindi, Marathi and English on a ₹1,500 feature phone. No app install, no literacy barrier.")

    chat_col, side_col = st.columns([2, 1])

    with chat_col:
        st.markdown(
            """
            <div class="chat-topbar">
                <span style="font-size:1.3rem;">🌾</span>
                <div>
                    AgriMatrix AI
                    <div class="status">online · typically replies instantly</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        chat_area = st.container()

        # ---- Scripted demo trigger -------------------------------------------------
        if not st.session_state.chat_started:
            st.info("Tap below to send Ramesh's question, or type your own.")
            if st.button("▶ Send: \"Nashik me 10 quintal pyaz kahan bechu?\"",
                         use_container_width=True, key="demo_send"):
                st.session_state.chat_log.append(
                    ("user", "Nashik me 10 quintal pyaz kahan bechu?")
                )
                st.session_state.chat_started = True
                st.rerun()

        typed = st.chat_input("Type a message…")
        if typed:
            st.session_state.chat_log.append(("user", typed))
            st.session_state.chat_started = True
            st.rerun()

        # ---- Bot replies: append with a simulated 1s delay -------------------------
        user_turns = sum(1 for role, _ in st.session_state.chat_log if role == "user")
        bot_turns = sum(1 for role, _ in st.session_state.chat_log if role == "bot")

        if user_turns > 0 and bot_turns == 0:
            with chat_area:
                st.markdown('<div class="chat-shell">', unsafe_allow_html=True)
                for role, text in st.session_state.chat_log:
                    st.markdown(bubble(role, text, "now"), unsafe_allow_html=True)
                st.markdown("</div>", unsafe_allow_html=True)
            time.sleep(1.0)  # simulated "typing…" latency
            st.session_state.chat_log.append(("bot", "Calculating best routes…"))
            time.sleep(1.0)
            st.session_state.chat_log.append((
                "bot",
                "The local mandi gives you <b>₹21,800</b> net. Delhi mandi gives you <b>₹21,080</b> net "
                "due to high travel cost. However, ITC needs onions 30&nbsp;km away. If you join the FPO "
                "shared truck, you will make <b>₹26,200</b> net.<br><br>"
                "आपका फ़ायदा: <b>+₹4,400</b> — और पैसा agle din UPI में।"
            ))
            st.rerun()

        # ---- Render the transcript -------------------------------------------------
        with chat_area:
            st.markdown('<div class="chat-shell">', unsafe_allow_html=True)
            if not st.session_state.chat_log:
                st.markdown(
                    bubble("bot", "नमस्ते Ramesh! 🌾 Aaj kya bechna hai? "
                                  "Fasal aur quantity likhiye.", "9:04 AM"),
                    unsafe_allow_html=True,
                )
            for role, text in st.session_state.chat_log:
                st.markdown(bubble(role, text, "9:0" + str(min(9, 5 + len(text) % 4)) + " AM"),
                            unsafe_allow_html=True)
            if st.session_state.contract_accepted:
                st.markdown(
                    bubble("bot",
                           "✅ Contract locked! <b>₹28,500</b> deposited in escrow by ITC. "
                           "Truck MH-15-AB-4471 will reach Lasalgaon at 5:30&nbsp;PM.",
                           "9:11 AM"),
                    unsafe_allow_html=True,
                )
            st.markdown("</div>", unsafe_allow_html=True)

        # ---- In-chat action --------------------------------------------------------
        if bot_turns >= 2 or (st.session_state.chat_started and len(st.session_state.chat_log) >= 3):
            if st.session_state.contract_accepted:
                st.success(
                    "✅ Contract Locked! ₹28,500 deposited in Escrow by ITC. "
                    "Funds will be released to your UPI upon delivery."
                )
                st.caption("Contract AGM-CTR-2026-0417 · Escrow ref ESC-88214 · UPI ramesh.pawar@ybl")
            else:
                if st.button("✅ Accept ITC contract & book shared truck",
                             use_container_width=True, key="accept_contract"):
                    with st.spinner("Locking escrow and reserving truck space…"):
                        time.sleep(1.0)
                    st.session_state.contract_accepted = True
                    st.session_state.escrow_locked = True
                    st.session_state.freight_booked = True
                    st.rerun()

        if st.session_state.chat_log:
            if st.button("↺ Reset conversation", key="reset_chat"):
                st.session_state.chat_log = []
                st.session_state.chat_started = False
                st.session_state.contract_accepted = False
                st.rerun()

    with side_col:
        st.markdown(
            """
            <div class="panel">
                <h4>Why chat, not an app</h4>
                <p class="sub">Ramesh already uses WhatsApp daily. Every extra install is a farmer we lose.
                The bot handles voice notes in Marathi, so reading is optional too.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(metric_card("Decision Time", "48 sec", "▼ from 2 days of phone calls", "down"),
                    unsafe_allow_html=True)
        st.write("")
        st.markdown(metric_card("Extra Earned", "₹4,400", "▲ on a single 10 Q lot", "up"),
                    unsafe_allow_html=True)
        st.write("")
        st.markdown(
            """
            <div class="panel">
                <h4>Behind the reply</h4>
                <p class="sub">
                Intent + entity parse → NRFP solve across 4 routes → live pooling capacity check →
                escrow eligibility → reply generated in the farmer's language.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ----------------------------------------------------------------------------
# FOOTER
# ----------------------------------------------------------------------------
st.markdown("---")
st.caption(
    "AgriMatrix AI · Smart India Hackathon 2026 prototype. "
    "All figures are simulated for demonstration; no live market or payment systems are connected."
)
