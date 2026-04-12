# pages/livestock.py
# Livestock Page - Animal management

import streamlit as st
import plotly.graph_objects as go
from datetime import datetime, timedelta

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    apply_dark_plotly,
    section_title,
    progress_bar,
)


def page_livestock():
    """Livestock management page with health chart, vaccination table, feed tracking, and log form."""

    page_title("Livestock", "Animal Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # KPIs — All four in one HTML block for identical size & same row
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div style="display:flex;flex-direction:row;gap:16px;'
        f'margin-bottom:20px;align-items:stretch;">'

        # Card 1 — Total Animals
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Total Animals</div>'
        f'<div class="kpi">650</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">Healthy population</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 2 — Health Cases
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Health Cases</div>'
        f'<div class="kpi">15</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-red">&#9650; +2 this month</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 3 — Births (current month)
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Births ({datetime.now().strftime("%b")})</div>'
        f'<div class="kpi">32</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">&#9650; +10% vs last month</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 4 — Feed Stock
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Feed Stock</div>'
        f'<div class="kpi">4.5 T</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-amber">&#9888; Reorder soon</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        f'</div>',
        unsafe_allow_html=True,
    )

    # -------------------------------------------------------------------------
    # HERD SUMMARY — Indian livestock
    # -------------------------------------------------------------------------
    herds = [
    ("&#128004;", "Cattle (Gir / Sahiwal)",    "245"),  
    ("🐃", "Buffalo (Murrah)",            "180"),  
    ("&#128016;", "Goat (Sirohi / Beetal)",     "160"),  
    ("&#128020;", "Poultry (Desi / Kadaknath)", "65"),   
    ]

    herd_cards = ""
    for icon, label, count in herds:
        herd_cards += (
            f'<div class="card" style="flex:1;margin:0;min-width:0;'
            f'text-align:center;padding:22px 10px;'
            f'display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;">'
            f'<div style="font-size:2.4rem;margin-bottom:8px;">{icon}</div>'
            f'<div style="font-size:1.6rem;font-weight:700;'
            f'color:{COLOR_SCHEME["title"]};">{count}</div>'
            f'<div style="color:{COLOR_SCHEME["muted"]};'
            f'font-size:0.85rem;">{label}</div>'
            f'</div>'
        )

    st.markdown(
        f'<div style="display:flex;flex-direction:row;gap:16px;'
        f'margin-bottom:20px;align-items:stretch;">'
        f'{herd_cards}'
        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(10)

    # -------------------------------------------------------------------------
    # HEALTH TREND CHART + FEED LEVELS
    # -------------------------------------------------------------------------
    ch1, ch2 = st.columns([1.5, 1], gap="medium")

    # Pre-compute months BEFORE the with blocks
    today  = datetime.now()
    months = [
        (today - timedelta(days=30 * i)).strftime("%b")
        for i in range(5, -1, -1)
    ]

    with ch1:
        # Compact standalone title card
        st.markdown(
            '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
            '<div class="card-title" style="margin:0;padding:0;">'
            'Monthly Health Cases &#8211; Last 6 Months</div>'
            '</div>',
            unsafe_allow_html=True,
        )

        fig = go.Figure()
        fig.add_trace(go.Scatter(
            name="Cattle", x=months, y=[4, 5, 3, 6, 5, 7],
            mode="lines+markers", fill="tozeroy",
            line=dict(color=COLOR_SCHEME["green"], width=2),
            fillcolor="rgba(34,197,94,0.1)",
        ))
        fig.add_trace(go.Scatter(
            name="Buffalo", x=months, y=[2, 3, 4, 2, 5, 5],
            mode="lines+markers", fill="tozeroy",
            line=dict(color=COLOR_SCHEME["blue"], width=2),
            fillcolor="rgba(59,130,246,0.1)",
        ))
        fig.add_trace(go.Scatter(
            name="Goat", x=months, y=[1, 2, 1, 1, 2, 3],
            mode="lines+markers",
            line=dict(color=COLOR_SCHEME["amber"], width=2),
        ))
        fig.update_layout(legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(apply_dark_plotly(fig, 270), use_container_width=True)

    with ch2:
        # Compact standalone title card
        st.markdown(
            '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
            '<div class="card-title" style="margin:0;padding:0;">'
            'Feed &amp; Supply Levels</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        spacer(8)
        progress_bar("Bhusa (Dry Fodder)",      72, "green")
        progress_bar("Green Fodder (Berseem)",  48, "amber")
        progress_bar("Cattle Feed (Dana)",      31, "amber")
        progress_bar("Mineral Mixture",         85, "green")
        progress_bar("Veterinary Medicines",    60, "blue")

    spacer(20)

    # -------------------------------------------------------------------------
    # VACCINATION SCHEDULE
    # -------------------------------------------------------------------------
    section_title("Vaccination Schedule", "&#128137;")

    vaccinations = [
        ("Cattle &#8211; FMD Vaccine (Raksha)",       "245", (today + timedelta(days=2)).strftime("%b %d"),  "Scheduled",   "gray"),
        ("Buffalo &#8211; HS (Haemorrhagic Septicaemia)","180",(today - timedelta(days=1)).strftime("%b %d"),"In Progress", "amber"),
        ("Poultry &#8211; Ranikhet Disease (RD)",      "65",  (today - timedelta(days=3)).strftime("%b %d"),  "Completed",   "green"),
        ("Cattle &#8211; Brucellosis",                 "120", (today + timedelta(days=8)).strftime("%b %d"),  "Scheduled",   "gray"),
        ("Goat &#8211; PPR Vaccine",                   "160", (today + timedelta(days=13)).strftime("%b %d"), "Scheduled",   "gray"),
    ]

    # Build header row
    v_header = (
        f'<div style="display:flex;padding:8px 0;'
        f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
        f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
        f'font-weight:600;text-transform:uppercase;">'
        f'<div style="flex:3;">Vaccination</div>'
        f'<div style="flex:1;text-align:center;">Animals</div>'
        f'<div style="flex:1.2;text-align:center;">Date</div>'
        f'<div style="flex:1;text-align:right;">Status</div>'
        f'</div>'
    )

    # Build data rows
    v_rows = ""
    for vacc, count, date, status, color in vaccinations:
        v_rows += (
            f'<div style="display:flex;align-items:center;'
            f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
            f'<div style="flex:3;font-weight:600;'
            f'color:{COLOR_SCHEME["title"]};font-size:0.9rem;">{vacc}</div>'
            f'<div style="flex:1;text-align:center;'
            f'color:{COLOR_SCHEME["text"]};font-weight:600;">{count}</div>'
            f'<div style="flex:1.2;text-align:center;'
            f'color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{date}</div>'
            f'<div style="flex:1;text-align:right;">'
            f'<span class="badge b-{color}">{status}</span>'
            f'</div>'
            f'</div>'
        )

    # Single complete card
    st.markdown(
        f'<div class="card">{v_header}{v_rows}</div>',
        unsafe_allow_html=True,
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # HEALTH LOG FORM
    # -------------------------------------------------------------------------
    section_title("Log Health Incident", "&#128203;")

    if "health_log" not in st.session_state:
        st.session_state["health_log"] = []

    with st.form("health_log_form", clear_on_submit=True):
        fc1, fc2 = st.columns(2, gap="medium")
        with fc1:
            animal_type    = st.selectbox("Animal Type", ["Cattle", "Buffalo", "Goat", "Poultry"])
            count_affected = st.number_input("Number Affected", min_value=1, step=1)
        with fc2:
            severity      = st.selectbox("Severity", ["Critical", "Moderate", "Minor"])
            incident_date = st.date_input("Date of Incident")

        symptoms = st.text_input(
            "Symptoms / Diagnosis",
            placeholder="e.g. Khurpaka (FMD), Theileriosis, respiratory distress",
        )
        treatment = st.text_area(
            "Treatment Given",
            placeholder="Describe treatment or medication administered...",
            height=80,
        )

        if st.form_submit_button("Log Incident"):
            if symptoms:
                st.session_state["health_log"].append({
                    "animal"   : animal_type,
                    "count"    : count_affected,
                    "severity" : severity,
                    "date"     : str(incident_date),
                    "symptoms" : symptoms,
                    "treatment": treatment,
                })
                st.success(
                    f"Health incident logged: **{animal_type}** ({count_affected} affected) "
                    f"— {severity} on {incident_date}"
                )
            else:
                st.warning("Please enter symptoms or a diagnosis.")

    # Show incidents logged this session
    if st.session_state["health_log"]:
        spacer(12)
        section_title("Incidents Logged This Session", "&#128203;")

        log_rows = ""
        for entry in reversed(st.session_state["health_log"]):
            sev_color = {
                "Critical": "red",
                "Moderate": "amber",
                "Minor"   : "green",
            }.get(entry["severity"], "gray")

            log_rows += (
                f'<div style="display:flex;align-items:center;'
                f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
                f'<div style="flex:2;font-weight:600;'
                f'color:{COLOR_SCHEME["title"]};font-size:0.9rem;">'
                f'{entry["animal"]} ({entry["count"]})</div>'
                f'<div style="flex:2;color:{COLOR_SCHEME["muted"]};'
                f'font-size:0.85rem;">{entry["symptoms"]}</div>'
                f'<div style="flex:1;text-align:center;'
                f'color:{COLOR_SCHEME["muted"]};font-size:0.82rem;">{entry["date"]}</div>'
                f'<div style="flex:1;text-align:right;">'
                f'<span class="badge b-{sev_color}">{entry["severity"]}</span>'
                f'</div>'
                f'</div>'
            )

        st.markdown(
            f'<div class="card">{log_rows}</div>',
            unsafe_allow_html=True,
        )

    spacer(24)