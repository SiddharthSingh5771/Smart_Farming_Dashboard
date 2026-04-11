# pages/livestock.py
# Livestock Page - Animal management

import streamlit as st
import plotly.graph_objects as go

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    apply_dark_plotly,
    section_title,
    progress_bar,
)


def page_livestock():
    """Livestock management page with health chart, vaccination table, feed tracking, and log form."""

    page_title("Livestock", "Animal Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")
    with k1:
        kpi_card("Total Animals", "650",   "Healthy population",   "green", "")
    with k2:
        kpi_card("Health Cases",  "15",    "&#9650; +2 this month",        "red",   "")
    with k3:
        kpi_card("Births (Oct)",  "32",    "&#9650; +10% vs last month",   "green", "")
    with k4:
        kpi_card("Feed Stock",    "4.5 T", "&#9888; Reorder soon",         "amber", "")

    spacer(20)

    # -------------------------------------------------------------------------
    # HERD SUMMARY CARDS
    # -------------------------------------------------------------------------
    hc1, hc2, hc3, hc4 = st.columns(4, gap="medium")
    herds = [
        ("&#128004;", "Cattle",  "245", "green"),
        ("&#128017;", "Sheep",   "320", "blue"),
        ("&#128020;", "Poultry", "65",  "amber"),
        ("&#128022;", "Swine",   "20",  "green"),
    ]
    for col, (icon, label, count, color) in zip([hc1, hc2, hc3, hc4], herds):
        with col:
            st.markdown(
                f'<div class="card" style="text-align:center;padding:22px 10px;">'
                f'<div style="font-size:2.4rem;margin-bottom:8px;">{icon}</div>'
                f'<div style="font-size:1.6rem;font-weight:700;color:{COLOR_SCHEME["title"]};">{count}</div>'
                f'<div style="color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{label}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

    spacer(20)

    # -------------------------------------------------------------------------
    # HEALTH TREND CHART + FEED LEVELS
    # -------------------------------------------------------------------------
    ch1, ch2 = st.columns([1.5, 1], gap="medium")

    with ch1:
        # Card header as its own complete element
        st.markdown(
            f'<div class="card-header">Monthly Health Cases &#8211; Last 6 Months</div>',
            unsafe_allow_html=True,
        )

        months = ["May", "Jun", "Jul", "Aug", "Sep", "Oct"]
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            name="Cattle", x=months, y=[4, 5, 3, 6, 5, 7],
            mode="lines+markers", fill="tozeroy",
            line=dict(color=COLOR_SCHEME["green"], width=2),
            fillcolor="rgba(34,197,94,0.1)",
        ))
        fig.add_trace(go.Scatter(
            name="Sheep", x=months, y=[2, 3, 4, 2, 5, 5],
            mode="lines+markers", fill="tozeroy",
            line=dict(color=COLOR_SCHEME["blue"], width=2),
            fillcolor="rgba(59,130,246,0.1)",
        ))
        fig.add_trace(go.Scatter(
            name="Poultry", x=months, y=[1, 2, 1, 1, 2, 3],
            mode="lines+markers",
            line=dict(color=COLOR_SCHEME["amber"], width=2),
        ))
        fig.update_layout(legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(apply_dark_plotly(fig, 270), use_container_width=True)

    with ch2:
        # Card header as its own complete element
        st.markdown(
            f'<div class="card-header">Feed &amp; Supply Levels</div>',
            unsafe_allow_html=True,
        )
        spacer(8)
        progress_bar("Hay Bales",              72, "green")
        progress_bar("Grain (Wheat)",          48, "amber")
        progress_bar("Grain (Maize)",          31, "amber")
        progress_bar("Mineral Supplements",    85, "green")
        progress_bar("Veterinary Supplies",    60, "blue")

    spacer(20)

    # -------------------------------------------------------------------------
    # VACCINATION SCHEDULE
    # -------------------------------------------------------------------------
    section_title("Vaccination Schedule", "&#128137;")

    vaccinations = [
        ("Cattle &#8211; FMD Vaccine",     "245", "Oct 14", "Scheduled",   "gray"),
        ("Sheep &#8211; Clostridial Shot", "320", "Oct 11", "In Progress", "amber"),
        ("Poultry &#8211; Newcastle Vax",  "65",  "Oct 09", "Completed",   "green"),
        ("Cattle &#8211; Brucellosis",     "120", "Oct 20", "Scheduled",   "gray"),
        ("Swine &#8211; Parvovirus",       "20",  "Oct 25", "Scheduled",   "gray"),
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

    # Single complete card with no unclosed divs
    st.markdown(
        f'<div class="card">{v_header}{v_rows}</div>',
        unsafe_allow_html=True,
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # HEALTH LOG FORM
    # -------------------------------------------------------------------------
    section_title("Log Health Incident", "&#128203;")

    with st.form("health_log_form", clear_on_submit=True):
        fc1, fc2 = st.columns(2, gap="medium")
        with fc1:
            animal_type    = st.selectbox("Animal Type", ["Cattle", "Sheep", "Poultry", "Swine"])
            count_affected = st.number_input("Number Affected", min_value=1, step=1)
        with fc2:
            severity      = st.selectbox("Severity", ["Critical", "Moderate", "Minor"])
            incident_date = st.date_input("Date of Incident")

        symptoms  = st.text_input(
            "Symptoms / Diagnosis",
            placeholder="e.g. Respiratory distress, limping",
        )
        treatment = st.text_area(
            "Treatment Given",
            placeholder="Describe treatment or medication administered...",
            height=80,
        )

        if st.form_submit_button("Log Incident"):
            if symptoms:
                st.success(
                    f"Health incident logged: **{animal_type}** ({count_affected} affected) "
                    f"— {severity} on {incident_date}"
                )
            else:
                st.warning("Please enter symptoms or a diagnosis.")

    spacer(24)