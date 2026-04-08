"""
IBM Finance AI Transformation — KPI Tracker Dashboard
Streamlit app for tracking AI-native workflow transformation progress.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, date
import numpy as np

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="IBM AI Finance KPI Tracker",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── IBM Brand Colors ──────────────────────────────────────────────────────────
NAVY     = "#001141"
IBM_BLUE = "#0f62fe"
WHITE    = "#ffffff"
TEAL     = "#009d9a"
GREEN    = "#198f38"
RED      = "#da1e28"
YELLOW   = "#f1c21b"
LT_GRAY  = "#f4f4f4"
DK_GRAY  = "#39393b"

# ── Global CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
    /* Main background */
    .stApp {{ background-color: #f4f6fb; }}

    /* Sidebar */
    [data-testid="stSidebar"] {{
        background-color: {NAVY} !important;
        border-right: 3px solid {IBM_BLUE};
    }}
    [data-testid="stSidebar"] * {{ color: {WHITE} !important; }}
    [data-testid="stSidebar"] .stSelectbox label {{ color: #a8c8ff !important; }}

    /* Headers */
    h1, h2, h3 {{ color: {NAVY}; font-family: 'IBM Plex Sans', Calibri, sans-serif; }}

    /* KPI cards */
    .kpi-card {{
        background: {WHITE};
        border-left: 5px solid {IBM_BLUE};
        border-radius: 4px;
        padding: 18px 20px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        margin-bottom: 8px;
    }}
    .kpi-value {{
        font-size: 2.2rem;
        font-weight: 700;
        color: {NAVY};
        font-family: 'IBM Plex Sans', Calibri, sans-serif;
        line-height: 1.1;
    }}
    .kpi-label {{
        font-size: 0.82rem;
        color: {DK_GRAY};
        font-family: 'IBM Plex Sans', Calibri, sans-serif;
        margin-top: 4px;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }}
    .kpi-delta {{
        font-size: 0.85rem;
        color: {GREEN};
        font-weight: 600;
    }}

    /* Section headers */
    .section-header {{
        background: {NAVY};
        color: {WHITE};
        padding: 10px 16px;
        border-radius: 4px;
        font-size: 1.05rem;
        font-weight: 700;
        margin: 16px 0 10px 0;
        font-family: 'IBM Plex Sans', Calibri, sans-serif;
    }}

    /* Status badges */
    .badge-complete   {{ background:{GREEN}; color:white; padding:3px 10px; border-radius:12px; font-size:0.78rem; font-weight:600; }}
    .badge-progress   {{ background:{IBM_BLUE}; color:white; padding:3px 10px; border-radius:12px; font-size:0.78rem; font-weight:600; }}
    .badge-notstarted {{ background:{DK_GRAY}; color:white; padding:3px 10px; border-radius:12px; font-size:0.78rem; font-weight:600; }}

    /* IBM blue accent line */
    .ibm-accent {{ background:{IBM_BLUE}; height:3px; border-radius:2px; margin:8px 0 16px 0; }}

    /* Table styling */
    .custom-table {{ border-collapse: collapse; width: 100%; font-family: Calibri, sans-serif; }}
    .custom-table th {{ background:{NAVY}; color:{WHITE}; padding:8px 12px; font-size:0.85rem; }}
    .custom-table td {{ padding:7px 12px; font-size:0.83rem; border-bottom:1px solid #e0e0e0; }}
    .custom-table tr:nth-child(even) td {{ background:{LT_GRAY}; }}
</style>
""", unsafe_allow_html=True)

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown(f"""
    <div style='text-align:center; padding: 20px 0 10px 0;'>
        <div style='font-size:2.2rem; font-weight:900; letter-spacing:0.05em; color:{WHITE};'>IBM</div>
        <div style='width:60%; height:3px; background:{IBM_BLUE}; margin:8px auto;'></div>
        <div style='font-size:0.78rem; color:#a8c8ff; letter-spacing:0.08em; text-transform:uppercase;'>
            AI-First Transformation
        </div>
        <div style='font-size:0.72rem; color:#6ea6ff; margin-top:2px;'>Finance Function</div>
    </div>
    <hr style='border-color:#1a3a6e; margin:14px 0;'>
    """, unsafe_allow_html=True)

    page = st.selectbox(
        "Navigate",
        ["Executive Dashboard", "Workflow Deep Dives", "Roadmap Tracker"],
        label_visibility="collapsed",
    )

    st.markdown("<hr style='border-color:#1a3a6e; margin:14px 0;'>", unsafe_allow_html=True)
    st.markdown(f"<div style='font-size:0.75rem; color:#6ea6ff;'>Last updated: April 2026</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='font-size:0.75rem; color:#6ea6ff;'>Model baseline: Q4 2025</div>", unsafe_allow_html=True)
    st.markdown(f"<div style='font-size:0.75rem; color:#6ea6ff; margin-top:8px;'>Prepared by: Sahil Modi</div>", unsafe_allow_html=True)

# ── Placeholder data (matches financial model) ────────────────────────────────

# Cumulative savings time series (monthly, 36 months)
np.random.seed(42)
months = pd.date_range("2025-01-01", periods=36, freq="MS")
# Ramp based on adoption curve: 50% yr1, 75% yr2, 90% yr3
monthly_savings_target = []
for i in range(36):
    yr = i // 12
    rate = [0.50, 0.75, 0.90][yr]
    base_monthly = 562.5e6 / 36  # average monthly
    monthly_savings_target.append(base_monthly * rate * (1 + np.random.normal(0, 0.05)))

cumulative_savings = np.cumsum(monthly_savings_target)

savings_df = pd.DataFrame({
    "Month": months,
    "Monthly Savings": monthly_savings_target,
    "Cumulative Savings": cumulative_savings,
})

# Workflow KPIs
workflow_data = {
    "Journal Entry & Close": {
        "color": IBM_BLUE,
        "progress": 0.62,
        "yr1": 87.0e6,
        "yr2": 131.2e6,
        "yr3": 157.5e6,
        "total": 375.7e6,
        "payback": "< 1",
        "kpis": {
            "Close Cycle Time (days)": {"current": 3.8, "target": 0.5, "unit": " days", "lower_is_better": True},
            "Journal Entry Error Rate (%)": {"current": 1.8, "target": 0.5, "unit": "%", "lower_is_better": True},
            "FTE Hours Freed per Quarter": {"current": 14000, "target": 28000, "unit": " hrs", "lower_is_better": False},
            "Cycle Time Reduction (%)": {"current": 45, "target": 90, "unit": "%", "lower_is_better": False},
            "Touchless JE Rate (%)": {"current": 55, "target": 90, "unit": "%", "lower_is_better": False},
        },
        "sparkline": [0, 0.8, 1.2, 1.9, 2.8, 3.5, 4.2, 5.1, 6.0, 6.8, 7.2, 7.8],
    },
    "Procure-to-Pay": {
        "color": TEAL,
        "progress": 0.48,
        "yr1": 30.6e6,
        "yr2": 37.6e6,
        "yr3": 41.5e6,
        "total": 109.7e6,
        "payback": "< 1",
        "kpis": {
            "Invoice Processing Cost ($)": {"current": 8.20, "target": 2.98, "unit": "", "lower_is_better": True},
            "Touchless Processing Rate (%)": {"current": 63, "target": 80, "unit": "%", "lower_is_better": False},
            "Invoice Exception Rate (%)": {"current": 11.2, "target": 5.0, "unit": "%", "lower_is_better": True},
            "Early Payment Discount Capture (%)": {"current": 42, "target": 80, "unit": "%", "lower_is_better": False},
            "Fraud Detection Hit Rate (%)": {"current": 78, "target": 95, "unit": "%", "lower_is_better": False},
        },
        "sparkline": [0, 1.2, 2.4, 4.0, 5.8, 7.2, 8.5, 9.9, 10.8, 11.5, 12.2, 13.1],
    },
    "FP&A Forecasting": {
        "color": "#6a00bf",
        "progress": 0.35,
        "yr1": 17.6e6,
        "yr2": 27.1e6,
        "yr3": 32.5e6,
        "total": 77.1e6,
        "payback": "< 1",
        "kpis": {
            "Analyst Time on Data Prep (%)": {"current": 52, "target": 25, "unit": "%", "lower_is_better": True},
            "Forecast Accuracy Improvement (%)": {"current": 10, "target": 24, "unit": "%", "lower_is_better": False},
            "Forecast Cycle Time (weeks)": {"current": 1.8, "target": 0.1, "unit": " wks", "lower_is_better": True},
            "Value-Add Analyst Time (%)": {"current": 48, "target": 75, "unit": "%", "lower_is_better": False},
            "Rolling Forecast Coverage (%)": {"current": 40, "target": 100, "unit": "%", "lower_is_better": False},
        },
        "sparkline": [0, 0.3, 0.6, 1.0, 1.4, 1.8, 2.4, 3.0, 3.8, 4.6, 5.4, 6.2],
    },
}

# Roadmap status data
roadmap_data = {
    "Journal Entry & Close": {
        "Q1": "Complete",
        "Q2": "In Progress",
        "Q3": "Not Started",
        "Q4": "Not Started",
        "tasks": {
            "Q1": "Audit Jobotx RPA; define agentic layer specs",
            "Q2": "Build & test watsonx Orchestrate integration",
            "Q3": "Pilot in 2 regions; measure cycle time",
            "Q4": "Full rollout; continuous reconciliation live",
        }
    },
    "Procure-to-Pay": {
        "Q1": "Complete",
        "Q2": "In Progress",
        "Q3": "Not Started",
        "Q4": "Not Started",
        "tasks": {
            "Q1": "Map 4-way match gaps; contract data audit",
            "Q2": "Extend to 5-way; deploy fraud detection agents",
            "Q3": "Pilot with top 50 vendors by volume",
            "Q4": "Scale to full vendor base; fully touchless",
        }
    },
    "FP&A Forecasting": {
        "Q1": "In Progress",
        "Q2": "Not Started",
        "Q3": "Not Started",
        "Q4": "Not Started",
        "tasks": {
            "Q1": "Integrate data pipelines; define forecast architecture",
            "Q2": "Build watsonx.ai models on historical data",
            "Q3": "Parallel run vs. manual forecast; validate",
            "Q4": "Continuous close live; analyst role redefined",
        }
    },
    "Governance": {
        "Q1": "In Progress",
        "Q2": "Not Started",
        "Q3": "Not Started",
        "Q4": "Not Started",
        "tasks": {
            "Q1": "Establish AI risk framework for Finance",
            "Q2": "SOX compliance layer deployed",
            "Q3": "Governance dashboards live",
            "Q4": "Full watsonx.governance coverage",
        }
    },
}

STATUS_COLORS = {
    "Complete":    (GREEN, "✓"),
    "In Progress": (IBM_BLUE, "▶"),
    "Not Started": (DK_GRAY, "○"),
}


def kpi_card(label, value, delta=None, unit="", color=IBM_BLUE):
    delta_html = f"<div class='kpi-delta'>▲ {delta}</div>" if delta else ""
    st.markdown(f"""
    <div class='kpi-card' style='border-left-color:{color};'>
        <div class='kpi-value'>{value}{unit}</div>
        <div class='kpi-label'>{label}</div>
        {delta_html}
    </div>
    """, unsafe_allow_html=True)


def progress_bar(label, pct, color=IBM_BLUE):
    bar_w = int(pct * 100)
    st.markdown(f"""
    <div style='margin-bottom:12px;'>
        <div style='display:flex; justify-content:space-between; font-size:0.82rem;
                    color:{DK_GRAY}; font-weight:600; margin-bottom:4px;'>
            <span>{label}</span><span>{bar_w}% complete</span>
        </div>
        <div style='background:#e0e0e0; border-radius:4px; height:10px; width:100%;'>
            <div style='background:{color}; width:{bar_w}%; height:10px; border-radius:4px;
                        transition:width 0.5s;'></div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def ibm_line():
    st.markdown("<div class='ibm-accent'></div>", unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 1: EXECUTIVE DASHBOARD
# ═══════════════════════════════════════════════════════════════════════════════
if page == "Executive Dashboard":
    st.markdown(f"<h1 style='color:{NAVY}; margin-bottom:2px;'>IBM Finance AI Transformation</h1>", unsafe_allow_html=True)
    st.markdown(f"<div style='color:{IBM_BLUE}; font-size:1.05rem; font-weight:600; margin-bottom:4px;'>Executive KPI Dashboard — Q2 2026</div>", unsafe_allow_html=True)
    ibm_line()

    # ── Headline KPI cards ────────────────────────────────────────────────────
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi_card("Total Savings to Date ($)", "$135.2M", delta="+22% vs. plan", color=IBM_BLUE)
    with col2:
        kpi_card("Hours Freed (Annual Run Rate)", "3.2M", unit=" hrs", delta="+400K vs. last quarter", color=TEAL)
    with col3:
        kpi_card("Touchless Processing Rate", "63%", unit="", delta="+13pp YTD", color=NAVY)
    with col4:
        kpi_card("Forecast Accuracy Improvement", "+10%", unit="", delta="Target: +24%", color="#6a00bf")

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Progress bars ──────────────────────────────────────────────────────────
    col_left, col_right = st.columns([1, 1.6])

    with col_left:
        st.markdown("<div class='section-header'>Workflow Completion vs. Target</div>", unsafe_allow_html=True)
        progress_bar("Journal Entry & Close", 0.62, IBM_BLUE)
        progress_bar("Procure-to-Pay", 0.48, TEAL)
        progress_bar("FP&A Forecasting", 0.35, "#6a00bf")
        progress_bar("Governance Framework", 0.55, NAVY)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("<div class='section-header'>3-Year Value Summary</div>", unsafe_allow_html=True)
        summary_df = pd.DataFrame({
            "Workflow": ["Journal Entry & Close", "Procure-to-Pay", "FP&A Forecasting", "TOTAL"],
            "Year 1":  ["$87.0M", "$30.6M", "$17.6M", "$135.2M"],
            "Year 2":  ["$131.2M", "$37.6M", "$27.1M", "$195.9M"],
            "Year 3":  ["$157.5M", "$41.5M", "$32.5M", "$231.4M"],
            "Total":   ["$375.7M", "$109.7M", "$77.1M", "$562.5M"],
        })
        st.dataframe(
            summary_df.style.apply(
                lambda row: [f"background-color:{IBM_BLUE}; color:white; font-weight:bold" if row.name == 3
                             else "" for _ in row], axis=1
            ),
            hide_index=True,
            use_container_width=True,
        )

    with col_right:
        st.markdown("<div class='section-header'>Cumulative Savings Over Time</div>", unsafe_allow_html=True)

        fig_cum = go.Figure()
        fig_cum.add_trace(go.Scatter(
            x=savings_df["Month"],
            y=savings_df["Cumulative Savings"] / 1e6,
            mode="lines",
            fill="tozeroy",
            line=dict(color=IBM_BLUE, width=3),
            fillcolor="rgba(15,98,254,0.12)",
            name="Cumulative Savings",
        ))
        # Year markers
        for yr, label_txt, x_val in [
            (1, "Yr 1 End", "2025-12-01"),
            (2, "Yr 2 End", "2026-12-01"),
        ]:
            fig_cum.add_vline(x=pd.Timestamp(x_val).timestamp() * 1000,
                              line_dash="dash", line_color=NAVY, line_width=1.5,
                              annotation_text=label_txt,
                              annotation_font_color=NAVY, annotation_font_size=10)
        fig_cum.update_layout(
            height=260,
            margin=dict(l=10, r=10, t=10, b=30),
            yaxis_title="Cumulative Savings ($M)",
            xaxis_title="",
            plot_bgcolor=WHITE,
            paper_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(gridcolor="#e8e8e8", tickprefix="$", ticksuffix="M"),
            xaxis=dict(gridcolor="#e8e8e8"),
            showlegend=False,
            font=dict(family="Calibri"),
        )
        st.plotly_chart(fig_cum, use_container_width=True)

        # Stacked bar by workflow
        st.markdown("<div class='section-header'>Annual Savings by Workflow</div>", unsafe_allow_html=True)
        bar_data = {
            "Year": ["Year 1", "Year 2", "Year 3"],
            "Journal Entry & Close": [87.0, 131.2, 157.5],
            "Procure-to-Pay": [30.6, 37.6, 41.5],
            "FP&A Forecasting": [17.6, 27.1, 32.5],
        }
        bar_df = pd.DataFrame(bar_data)
        fig_bar = go.Figure()
        colors = [IBM_BLUE, TEAL, "#6a00bf"]
        for wf, color in zip(["Journal Entry & Close", "Procure-to-Pay", "FP&A Forecasting"], colors):
            fig_bar.add_trace(go.Bar(name=wf, x=bar_df["Year"], y=bar_df[wf], marker_color=color))
        fig_bar.update_layout(
            barmode="stack",
            height=220,
            margin=dict(l=10, r=10, t=10, b=30),
            yaxis_title="Net Savings ($M)",
            plot_bgcolor=WHITE,
            paper_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(gridcolor="#e8e8e8", tickprefix="$", ticksuffix="M"),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="left", x=0, font=dict(size=9)),
            font=dict(family="Calibri"),
        )
        st.plotly_chart(fig_bar, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 2: WORKFLOW DEEP DIVES
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "Workflow Deep Dives":
    st.markdown(f"<h1 style='color:{NAVY}; margin-bottom:2px;'>Workflow Deep Dives</h1>", unsafe_allow_html=True)
    ibm_line()

    selected_workflow = st.selectbox(
        "Select Workflow",
        list(workflow_data.keys()),
        format_func=lambda x: x,
    )

    wf = workflow_data[selected_workflow]
    color = wf["color"]

    # Header metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        kpi_card("Year 1 Savings", f"${wf['yr1']/1e6:.1f}M", color=color)
    with col2:
        kpi_card("3-Year Total Value", f"${wf['total']/1e6:.1f}M", color=color)
    with col3:
        kpi_card("Payback Period", f"{wf['payback']} month", color=color)
    with col4:
        kpi_card("Program Completion", f"{int(wf['progress']*100)}%", color=color)

    st.markdown("<br>", unsafe_allow_html=True)
    col_left, col_right = st.columns([1.2, 1])

    with col_left:
        st.markdown("<div class='section-header'>KPI Performance vs. Target</div>", unsafe_allow_html=True)

        kpi_rows = []
        for kpi_name, kpi_vals in wf["kpis"].items():
            curr = kpi_vals["current"]
            tgt  = kpi_vals["target"]
            unit = kpi_vals["unit"]
            lib  = kpi_vals["lower_is_better"]
            if lib:
                pct_to_goal = max(0, min(100, int((1 - (curr - tgt) / max(abs(curr), 0.001)) * 100))) if curr != tgt else 100
            else:
                pct_to_goal = max(0, min(100, int((curr / max(tgt, 0.001)) * 100))) if tgt != 0 else 100
            status = "On Track" if pct_to_goal >= 70 else ("At Risk" if pct_to_goal >= 40 else "Behind")
            kpi_rows.append({
                "KPI": kpi_name,
                "Current": f"{curr}{unit}",
                "Target": f"{tgt}{unit}",
                "% to Goal": f"{pct_to_goal}%",
                "Status": status,
            })

        kpi_df = pd.DataFrame(kpi_rows)

        def color_status(val):
            if val == "On Track":
                return f"background-color:{GREEN}; color:white; font-weight:bold; border-radius:8px;"
            elif val == "At Risk":
                return f"background-color:{YELLOW}; color:{NAVY}; font-weight:bold; border-radius:8px;"
            else:
                return f"background-color:{RED}; color:white; font-weight:bold; border-radius:8px;"

        styled = kpi_df.style.map(color_status, subset=["Status"])
        st.dataframe(styled, hide_index=True, use_container_width=True, height=240)

        # Progress bars per KPI
        st.markdown("<div class='section-header'>KPI Progress Bars</div>", unsafe_allow_html=True)
        for row in kpi_rows:
            pct = int(row["% to Goal"].replace("%", "")) / 100
            progress_bar(row["KPI"], min(pct, 1.0), color=color)

    with col_right:
        st.markdown("<div class='section-header'>Cumulative Value Trajectory</div>", unsafe_allow_html=True)
        spark_months = [f"M{i+1}" for i in range(12)]
        fig_spark = go.Figure()
        fig_spark.add_trace(go.Scatter(
            x=spark_months,
            y=wf["sparkline"],
            mode="lines+markers",
            line=dict(color=color, width=3),
            marker=dict(color=color, size=6),
            fill="tozeroy",
            fillcolor=f"rgba({int(color[1:3],16)},{int(color[3:5],16)},{int(color[5:7],16)},0.1)",
            name="Cumulative Value",
        ))
        fig_spark.update_layout(
            height=230,
            margin=dict(l=10, r=10, t=10, b=30),
            yaxis_title="Cumulative Value ($M)",
            plot_bgcolor=WHITE,
            paper_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(gridcolor="#e8e8e8", tickprefix="$", ticksuffix="M"),
            xaxis=dict(gridcolor="#e8e8e8"),
            showlegend=False,
            font=dict(family="Calibri"),
        )
        st.plotly_chart(fig_spark, use_container_width=True)

        st.markdown("<div class='section-header'>Year-by-Year Breakdown</div>", unsafe_allow_html=True)
        fig_yr = go.Figure(go.Bar(
            x=["Year 1", "Year 2", "Year 3"],
            y=[wf["yr1"]/1e6, wf["yr2"]/1e6, wf["yr3"]/1e6],
            marker_color=[color, color, color],
            marker_opacity=[0.6, 0.8, 1.0],
            text=[f"${v:.1f}M" for v in [wf["yr1"]/1e6, wf["yr2"]/1e6, wf["yr3"]/1e6]],
            textposition="outside",
        ))
        fig_yr.update_layout(
            height=220,
            margin=dict(l=10, r=10, t=30, b=20),
            yaxis_title="Net Savings ($M)",
            plot_bgcolor=WHITE,
            paper_bgcolor="rgba(0,0,0,0)",
            yaxis=dict(gridcolor="#e8e8e8"),
            font=dict(family="Calibri"),
            showlegend=False,
        )
        st.plotly_chart(fig_yr, use_container_width=True)


# ═══════════════════════════════════════════════════════════════════════════════
# PAGE 3: ROADMAP TRACKER
# ═══════════════════════════════════════════════════════════════════════════════
elif page == "Roadmap Tracker":
    st.markdown(f"<h1 style='color:{NAVY}; margin-bottom:2px;'>Implementation Roadmap Tracker</h1>", unsafe_allow_html=True)
    ibm_line()

    quarters = ["Q1", "Q2", "Q3", "Q4"]
    workstreams = list(roadmap_data.keys())

    # User-editable status
    st.markdown("<div class='section-header'>Update Workstream Status</div>", unsafe_allow_html=True)
    status_options = ["Not Started", "In Progress", "Complete"]

    # Initialize session state
    if "roadmap_status" not in st.session_state:
        st.session_state.roadmap_status = {
            ws: {q: roadmap_data[ws][q] for q in quarters}
            for ws in workstreams
        }

    col_ws, col_q, col_status, col_btn = st.columns([2, 1, 1.5, 0.8])
    with col_ws:
        edit_ws = st.selectbox("Workstream", workstreams, label_visibility="visible")
    with col_q:
        edit_q = st.selectbox("Quarter", quarters, label_visibility="visible")
    with col_status:
        current_val = st.session_state.roadmap_status[edit_ws][edit_q]
        new_status = st.selectbox("Status", status_options,
                                   index=status_options.index(current_val),
                                   label_visibility="visible")
    with col_btn:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("Update", use_container_width=True):
            st.session_state.roadmap_status[edit_ws][edit_q] = new_status
            st.rerun()

    st.markdown("<br>", unsafe_allow_html=True)

    # Roadmap table
    st.markdown("<div class='section-header'>Q1–Q4 2026 Roadmap Status</div>", unsafe_allow_html=True)

    header_cols = st.columns([2.5, 1.5, 1.5, 1.5, 1.5])
    header_labels = ["Workstream"] + quarters
    header_cols[0].markdown(f"<div style='background:{NAVY}; color:{WHITE}; padding:8px 12px; border-radius:4px; font-weight:700; font-size:0.85rem;'>Workstream</div>", unsafe_allow_html=True)
    for col, q in zip(header_cols[1:], quarters):
        col.markdown(f"<div style='background:{IBM_BLUE}; color:{WHITE}; padding:8px 12px; border-radius:4px; font-weight:700; font-size:0.85rem; text-align:center;'>{q}</div>", unsafe_allow_html=True)

    for ws in workstreams:
        cols = st.columns([2.5, 1.5, 1.5, 1.5, 1.5])
        cols[0].markdown(f"<div style='padding:10px 12px; font-weight:600; font-size:0.85rem; background:{LT_GRAY}; border-radius:4px; height:72px; display:flex; align-items:flex-start; flex-direction:column; justify-content:center;'>{ws}</div>", unsafe_allow_html=True)
        for col, q in zip(cols[1:], quarters):
            status = st.session_state.roadmap_status[ws][q]
            task   = roadmap_data[ws]["tasks"][q]
            bg_c, icon = STATUS_COLORS[status]
            col.markdown(f"""
            <div style='background:{LT_GRAY}; border-radius:4px; padding:8px 10px; height:72px; font-size:0.77rem; color:{DK_GRAY};'>
                <span style='background:{bg_c}; color:white; border-radius:10px; padding:2px 7px; font-size:0.7rem; font-weight:700;'>{icon} {status}</span>
                <div style='margin-top:5px; line-height:1.3;'>{task}</div>
            </div>
            """, unsafe_allow_html=True)
        st.markdown("<div style='height:6px;'></div>", unsafe_allow_html=True)

    # Program Health Score
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='section-header'>Overall Program Health Score</div>", unsafe_allow_html=True)

    total_items = len(workstreams) * len(quarters)
    complete = sum(
        1 for ws in workstreams for q in quarters
        if st.session_state.roadmap_status[ws][q] == "Complete"
    )
    in_progress = sum(
        1 for ws in workstreams for q in quarters
        if st.session_state.roadmap_status[ws][q] == "In Progress"
    )
    health_score = int((complete + in_progress * 0.5) / total_items * 100)
    health_color = GREEN if health_score >= 70 else (YELLOW if health_score >= 40 else RED)
    health_label = "On Track" if health_score >= 70 else ("At Risk" if health_score >= 40 else "Behind Plan")

    col_h1, col_h2, col_h3 = st.columns(3)
    with col_h1:
        kpi_card("Program Health Score", f"{health_score}%", color=health_color)
    with col_h2:
        kpi_card("Milestones Complete", f"{complete} / {total_items}", color=IBM_BLUE)
    with col_h3:
        kpi_card("Status", health_label, color=health_color)

    # Gantt-style chart
    st.markdown("<div class='section-header'>Roadmap Gantt View</div>", unsafe_allow_html=True)
    gantt_rows = []
    q_dates = {"Q1": ("2026-01-01", "2026-03-31"), "Q2": ("2026-04-01", "2026-06-30"),
               "Q3": ("2026-07-01", "2026-09-30"), "Q4": ("2026-10-01", "2026-12-31")}
    status_color_map = {"Complete": GREEN, "In Progress": IBM_BLUE, "Not Started": "#cccccc"}

    for ws in workstreams:
        for q in quarters:
            status = st.session_state.roadmap_status[ws][q]
            gantt_rows.append({
                "Workstream": ws,
                "Quarter": q,
                "Start": q_dates[q][0],
                "End":   q_dates[q][1],
                "Status": status,
                "Color": status_color_map[status],
            })

    fig_gantt = go.Figure()
    ws_order = list(reversed(workstreams))
    for row in gantt_rows:
        fig_gantt.add_trace(go.Bar(
            x=[(pd.Timestamp(row["End"]) - pd.Timestamp(row["Start"])).days],
            y=[row["Workstream"]],
            base=[(pd.Timestamp(row["Start"]) - pd.Timestamp("2026-01-01")).days],
            orientation="h",
            marker_color=row["Color"],
            marker_line_color="white",
            marker_line_width=1.5,
            hovertemplate=f"<b>{row['Workstream']}</b><br>{row['Quarter']}: {row['Status']}<extra></extra>",
            showlegend=False,
        ))

    fig_gantt.update_layout(
        barmode="overlay",
        height=280,
        margin=dict(l=10, r=10, t=10, b=40),
        plot_bgcolor=WHITE,
        paper_bgcolor="rgba(0,0,0,0)",
        yaxis=dict(categoryorder="array", categoryarray=ws_order, gridcolor="#e8e8e8"),
        xaxis=dict(
            tickvals=[0, 90, 181, 273, 365],
            ticktext=["Jan 2026", "Apr 2026", "Jul 2026", "Oct 2026", "Jan 2027"],
            gridcolor="#e8e8e8",
        ),
        font=dict(family="Calibri"),
    )

    # Add legend manually
    for status, color in status_color_map.items():
        fig_gantt.add_trace(go.Bar(x=[None], y=[None], marker_color=color, name=status, showlegend=True))
    fig_gantt.update_layout(legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, font=dict(size=10)))
    st.plotly_chart(fig_gantt, use_container_width=True)
