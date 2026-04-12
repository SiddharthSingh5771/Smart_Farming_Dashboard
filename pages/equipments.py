# pages/equipments.py
# Equipment Page - Machinery and tools management

import streamlit as st
import plotly.graph_objects as go
from datetime import datetime, timedelta

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    apply_dark_plotly,
    section_title,
    progress_bar,
)


def page_equipments():
    """Equipment management page with status table, utilization chart, and maintenance scheduling."""

    page_title("Equipment", "Machinery &amp; Tools")
    spacer(10)

    # -------------------------------------------------------------------------
    # KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")
    with k1:
        kpi_card("Total Units",    "18", "5 categories",         "green", "")
    with k2:
        kpi_card("Operational",    "13", "72% availability",     "green", "")
    with k3:
        kpi_card("In Maintenance", "3",  "Est. back in 2 days",  "amber", "")
    with k4:
        kpi_card("Service Due",    "2",  "Schedule immediately", "red",   "")

    spacer(20)

    # -------------------------------------------------------------------------
    # EQUIPMENT STATUS TABLE
    # -------------------------------------------------------------------------
    section_title("Equipment Status", "&#128664;")

    # equipment_display: plain text names used in selectbox widgets (no HTML entities)
    # equipment: HTML-safe names used only in the rendered HTML table
    equipment_display = [
        "Tractor – John Deere 6M",
        "Harvester – Case IH 8250",
        "Irrigation Pump #1",
        "Irrigation Pump #2",
        "Sprayer – Hardi Commander",
        "Tractor – Kubota M7",
        "Seeder – Amazone D9",
        "Loader – JCB 3CX",
    ]
    equipment = [
        ("Tractor &#8211; John Deere 6M",   "Field Work",        "Operational", "green", "87%", "1,240 hrs"),
        ("Harvester &#8211; Case IH 8250",  "Harvesting",        "Operational", "green", "61%", "890 hrs"),
        ("Irrigation Pump #1",              "Water Supply",      "Maintenance", "amber", "45%", "340 hrs"),
        ("Irrigation Pump #2",              "Water Supply",      "Operational", "green", "78%", "512 hrs"),
        ("Sprayer &#8211; Hardi Commander", "Crop Protection",   "Operational", "green", "92%", "210 hrs"),
        ("Tractor &#8211; Kubota M7",       "Field Work",        "Service Due", "red",   "12%", "2,100 hrs"),
        ("Seeder &#8211; Amazone D9",       "Planting",          "Operational", "green", "55%", "430 hrs"),
        ("Loader &#8211; JCB 3CX",          "Material Handling", "Maintenance", "amber", "30%", "680 hrs"),
    ]

    # Build header row
    eq_header = (
        f'<div style="display:flex;padding:8px 0;'
        f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
        f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
        f'font-weight:600;text-transform:uppercase;">'
        f'<div style="flex:3;">Equipment</div>'
        f'<div style="flex:1.5;">Category</div>'
        f'<div style="flex:1;text-align:center;">Fuel</div>'
        f'<div style="flex:1.2;text-align:center;">Hours</div>'
        f'<div style="flex:1;text-align:right;">Status</div>'
        f'</div>'
    )

    # Build data rows
    eq_rows = ""
    for eq_name, category, status, color, fuel, hours in equipment:
        eq_rows += (
            f'<div style="display:flex;align-items:center;'
            f'padding:11px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
            f'<div style="flex:3;font-weight:600;'
            f'color:{COLOR_SCHEME["title"]};font-size:0.9rem;">{eq_name}</div>'
            f'<div style="flex:1.5;color:{COLOR_SCHEME["muted"]};'
            f'font-size:0.85rem;">{category}</div>'
            f'<div style="flex:1;text-align:center;font-weight:600;'
            f'color:{COLOR_SCHEME["text"]};">{fuel}</div>'
            f'<div style="flex:1.2;text-align:center;'
            f'color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{hours}</div>'
            f'<div style="flex:1;text-align:right;">'
            f'<span class="badge b-{color}">{status}</span>'
            f'</div>'
            f'</div>'
        )

    # Single complete card — no unclosed divs
    st.markdown(
        f'<div class="card">{eq_header}{eq_rows}</div>',
        unsafe_allow_html=True,
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # UTILIZATION CHART + FUEL LEVELS
    # -------------------------------------------------------------------------
    ch1, ch2 = st.columns([1.5, 1], gap="medium")

    with ch1:
        # Standalone complete card-header — no wrapping card div
        st.markdown(
            f'<div class="card-header">4-Month Utilization (%)</div>',
            unsafe_allow_html=True,
        )

        months = ["Jan", "Feb", "Mar", "Apr"]
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            name="Tractors", x=months, y=[78, 82, 75, 87],
            mode="lines+markers",
            line=dict(color=COLOR_SCHEME["green"], width=2),
        ))
        fig.add_trace(go.Scatter(
            name="Harvesters", x=months, y=[55, 60, 65, 61],
            mode="lines+markers",
            line=dict(color=COLOR_SCHEME["blue"], width=2),
        ))
        fig.add_trace(go.Scatter(
            name="Irrigation", x=months, y=[70, 68, 72, 61],
            mode="lines+markers",
            line=dict(color=COLOR_SCHEME["amber"], width=2),
        ))
        fig.update_layout(legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(apply_dark_plotly(fig, 260), use_container_width=True)

    with ch2:
        # Standalone complete card-header — no wrapping card div
        st.markdown(
            f'<div class="card-header">Fuel &amp; Supply Levels</div>',
            unsafe_allow_html=True,
        )
        spacer(8)
        progress_bar("Diesel Tank A",  68, "green")
        progress_bar("Diesel Tank B",  42, "amber")
        progress_bar("Petrol Reserve", 55, "green")
        progress_bar("DEF",            80, "blue")
        progress_bar("Hydraulic Oil",  35, "amber")

    spacer(20)

    # -------------------------------------------------------------------------
    # MAINTENANCE SCHEDULE
    # -------------------------------------------------------------------------
    section_title("Maintenance Schedule", "&#128295;")

    today = datetime.now()
    maintenance = [
        ("Tractor &#8211; Kubota M7",      "Full Service",       "Overdue",     (today - timedelta(days=4)).strftime("%b %d"),  "red",   "Miguel Torres"),
        ("Irrigation Pump #1",             "Seal Replacement",   "In Progress", (today - timedelta(days=1)).strftime("%b %d"),  "amber", "John Smith"),
        ("Loader &#8211; JCB 3CX",         "Hydraulic Check",    "Scheduled",   (today + timedelta(days=3)).strftime("%b %d"),  "gray",  "Ahmed Hassan"),
        ("Harvester &#8211; Case IH 8250", "Pre-Season Service", "Scheduled",   (today + timedelta(days=8)).strftime("%b %d"),  "gray",  "Maria Garcia"),
        ("Sprayer &#8211; Hardi Commander","Nozzle Calibration", "Scheduled",   (today + timedelta(days=10)).strftime("%b %d"), "gray",  "Lisa Chen"),
    ]

    # Build header row
    m_header = (
        f'<div style="display:flex;padding:8px 0;'
        f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
        f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
        f'font-weight:600;text-transform:uppercase;">'
        f'<div style="flex:2.5;">Equipment</div>'
        f'<div style="flex:2;">Task</div>'
        f'<div style="flex:1.5;">Assigned To</div>'
        f'<div style="flex:1;text-align:center;">Due Date</div>'
        f'<div style="flex:1;text-align:right;">Status</div>'
        f'</div>'
    )

    # Build data rows
    m_rows = ""
    for eq, task, status, due, color, tech in maintenance:
        m_rows += (
            f'<div style="display:flex;align-items:center;'
            f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
            f'<div style="flex:2.5;font-weight:600;'
            f'color:{COLOR_SCHEME["title"]};font-size:0.9rem;">{eq}</div>'
            f'<div style="flex:2;color:{COLOR_SCHEME["text"]};'
            f'font-size:0.85rem;">{task}</div>'
            f'<div style="flex:1.5;color:{COLOR_SCHEME["muted"]};'
            f'font-size:0.85rem;">{tech}</div>'
            f'<div style="flex:1;text-align:center;'
            f'color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{due}</div>'
            f'<div style="flex:1;text-align:right;">'
            f'<span class="badge b-{color}">{status}</span>'
            f'</div>'
            f'</div>'
        )

    # Single complete card — no unclosed divs
    st.markdown(
        f'<div class="card">{m_header}{m_rows}</div>',
        unsafe_allow_html=True,
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # LOG MAINTENANCE FORM
    # -------------------------------------------------------------------------
    section_title("Log Maintenance", "&#128203;")

    with st.form("maintenance_form", clear_on_submit=True):
        fc1, fc2 = st.columns(2, gap="medium")
        with fc1:
            eq_name    = st.selectbox("Equipment", equipment_display)
            maint_type = st.selectbox(
                "Maintenance Type",
                ["Routine Service", "Repair", "Inspection", "Replacement", "Calibration"],
            )
        with fc2:
            technician = st.text_input("Technician Name", placeholder="e.g. John Smith")
            maint_date = st.date_input("Date Performed")

        cost  = st.number_input("Cost ($)", min_value=0.0, step=10.0, format="%.2f")
        notes = st.text_area(
            "Notes",
            placeholder="Describe the maintenance work performed...",
            height=80,
        )

        if st.form_submit_button("Log Maintenance"):
            if technician:
                if "maintenance_log" not in st.session_state:
                    st.session_state["maintenance_log"] = []
                st.session_state["maintenance_log"].append({
                    "equipment": eq_name,
                    "type": maint_type,
                    "technician": technician,
                    "date": str(maint_date),
                    "cost": cost,
                    "notes": notes,
                })
                st.success(
                    f"Maintenance logged for **{eq_name}** — "
                    f"{maint_type} on {maint_date} (${cost:.2f})"
                )
            else:
                st.warning("Please enter a technician name.")

    # Show maintenance entries logged this session
    if st.session_state.get("maintenance_log"):
        spacer(12)
        section_title("Maintenance Logged This Session", "&#128203;")
        log_rows = ""
        for entry in reversed(st.session_state["maintenance_log"]):
            log_rows += (
                f'<div style="display:flex;align-items:center;'
                f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
                f'<div style="flex:2.5;font-weight:600;color:{COLOR_SCHEME["title"]};'
                f'font-size:0.9rem;">{entry["equipment"]}</div>'
                f'<div style="flex:2;color:{COLOR_SCHEME["text"]};font-size:0.85rem;">{entry["type"]}</div>'
                f'<div style="flex:1.5;color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{entry["technician"]}</div>'
                f'<div style="flex:1;text-align:center;color:{COLOR_SCHEME["muted"]};'
                f'font-size:0.85rem;">{entry["date"]}</div>'
                f'<div style="flex:1;text-align:right;color:{COLOR_SCHEME["green"]};'
                f'font-weight:600;">${entry["cost"]:.2f}</div>'
                f'</div>'
            )
        st.markdown(
            f'<div class="card">{log_rows}</div>',
            unsafe_allow_html=True,
        )

    spacer(24)