# pages/equipments.py
# Equipment Page - Machinery and tools management

import streamlit as st
import plotly.graph_objects as go

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    apply_dark_plotly,
    section_title,
    progress_bar
)


def page_equipments():
    """Equipment management page with status table, utilization chart, and maintenance scheduling."""
    page_title("Equipment", "Machinery & Tools")
    spacer(10)

    # -------------------------------------------------------------------------
    # KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")
    with k1:
        kpi_card("Total Units",    "18",  "5 categories",          "green", "")
    with k2:
        kpi_card("Operational",    "13",  "72% availability",      "green", "")
    with k3:
        kpi_card("In Maintenance", "3",   "Est. back in 2 days",   "amber", "")
    with k4:
        kpi_card("Service Due",    "2",   "Schedule immediately",  "red",   "")

    spacer(20)

    # -------------------------------------------------------------------------
    # EQUIPMENT STATUS TABLE  (pure HTML – single call)
    # -------------------------------------------------------------------------
    section_title("Equipment Status", "🚜")

    equipment = [
        ("Tractor – John Deere 6M",  "Field Work",     "Operational",   "green",  "87%", "1,240 hrs"),
        ("Harvester – Case IH 8250", "Harvesting",     "Operational",   "green",  "61%", "890 hrs"),
        ("Irrigation Pump #1",       "Water Supply",   "Maintenance",   "amber",  "45%", "340 hrs"),
        ("Irrigation Pump #2",       "Water Supply",   "Operational",   "green",  "78%", "512 hrs"),
        ("Sprayer – Hardi Commander","Crop Protection","Operational",   "green",  "92%", "210 hrs"),
        ("Tractor – Kubota M7",      "Field Work",     "Service Due",   "red",    "12%", "2,100 hrs"),
        ("Seeder – Amazone D9",      "Planting",       "Operational",   "green",  "55%", "430 hrs"),
        ("Loader – JCB 3CX",         "Material Handling","Maintenance", "amber",  "30%", "680 hrs"),
    ]

    eq_header = f"""
    <div style="display:flex; padding:8px 0; border-bottom:2px solid {COLOR_SCHEME['border']};
        font-size:0.8rem; color:{COLOR_SCHEME['muted']}; font-weight:600; text-transform:uppercase;">
        <div style="flex:3;">Equipment</div>
        <div style="flex:1.5;">Category</div>
        <div style="flex:1; text-align:center;">Fuel</div>
        <div style="flex:1.2; text-align:center;">Hours</div>
        <div style="flex:1; text-align:right;">Status</div>
    </div>"""

    eq_rows = ""
    for eq_name, category, status, color, fuel, hours in equipment:
        eq_rows += f"""
        <div style="display:flex; align-items:center;
            padding:11px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
            <div style="flex:3; font-weight:600; color:{COLOR_SCHEME['title']}; font-size:0.9rem;">{eq_name}</div>
            <div style="flex:1.5; color:{COLOR_SCHEME['muted']}; font-size:0.85rem;">{category}</div>
            <div style="flex:1; text-align:center; font-weight:600; color:{COLOR_SCHEME['text']};">{fuel}</div>
            <div style="flex:1.2; text-align:center; color:{COLOR_SCHEME['muted']}; font-size:0.85rem;">{hours}</div>
            <div style="flex:1; text-align:right;">
                <span class="badge b-{color}">{status}</span>
            </div>
        </div>"""

    st.markdown(
        f"""<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
        {eq_header}{eq_rows}
        </div>""",
        unsafe_allow_html=True
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # UTILIZATION CHART + FUEL LEVELS
    # -------------------------------------------------------------------------
    ch1, ch2 = st.columns([1.5, 1], gap="medium")

    with ch1:
        st.markdown(
            """<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title'>4-Month Utilization (%)</div>
            </div>""",
            unsafe_allow_html=True
        )
        months = ["Jan", "Feb", "Mar", "Apr"]
        fig = go.Figure()
        fig.add_trace(go.Scatter(name="Tractors",  x=months, y=[78, 82, 75, 87],
                                  mode="lines+markers", line=dict(color=COLOR_SCHEME["green"], width=2)))
        fig.add_trace(go.Scatter(name="Harvesters",x=months, y=[55, 60, 65, 61],
                                  mode="lines+markers", line=dict(color=COLOR_SCHEME["blue"], width=2)))
        fig.add_trace(go.Scatter(name="Irrigation", x=months, y=[70, 68, 72, 61],
                                  mode="lines+markers", line=dict(color=COLOR_SCHEME["amber"], width=2)))
        fig.update_layout(legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(apply_dark_plotly(fig, 260), use_container_width=True)

    with ch2:
        st.markdown(
            """<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title'>Fuel & Supply Levels</div>
            </div>""",
            unsafe_allow_html=True
        )
        spacer(8)
        progress_bar("Diesel Tank A",   68, "green")
        progress_bar("Diesel Tank B",   42, "amber")
        progress_bar("Petrol Reserve",  55, "green")
        progress_bar("Lubricants",      80, "blue")
        progress_bar("Hydraulic Oil",   35, "amber")

    spacer(20)

    # -------------------------------------------------------------------------
    # MAINTENANCE SCHEDULE  (pure HTML – single call)
    # -------------------------------------------------------------------------
    section_title("Maintenance Schedule", "🔧")

    maintenance = [
        ("Tractor – Kubota M7",      "Full Service",       "Overdue",    "Oct 08", "red",   "Miguel Torres"),
        ("Irrigation Pump #1",       "Seal Replacement",   "In Progress","Oct 11", "amber", "John Smith"),
        ("Loader – JCB 3CX",         "Hydraulic Check",    "Scheduled",  "Oct 15", "gray",  "Ahmed Hassan"),
        ("Harvester – Case IH 8250", "Pre-Season Service", "Scheduled",  "Oct 20", "gray",  "Maria Garcia"),
        ("Sprayer – Hardi Commander","Nozzle Calibration", "Scheduled",  "Oct 22", "gray",  "Lisa Chen"),
    ]

    m_header = f"""
    <div style="display:flex; padding:8px 0; border-bottom:2px solid {COLOR_SCHEME['border']};
        font-size:0.8rem; color:{COLOR_SCHEME['muted']}; font-weight:600; text-transform:uppercase;">
        <div style="flex:2.5;">Equipment</div>
        <div style="flex:2;">Task</div>
        <div style="flex:1.5;">Assigned To</div>
        <div style="flex:1; text-align:center;">Due Date</div>
        <div style="flex:1; text-align:right;">Status</div>
    </div>"""

    m_rows = ""
    for eq, task, status, due, color, tech in maintenance:
        m_rows += f"""
        <div style="display:flex; align-items:center;
            padding:10px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
            <div style="flex:2.5; font-weight:600; color:{COLOR_SCHEME['title']}; font-size:0.9rem;">{eq}</div>
            <div style="flex:2; color:{COLOR_SCHEME['text']}; font-size:0.85rem;">{task}</div>
            <div style="flex:1.5; color:{COLOR_SCHEME['muted']}; font-size:0.85rem;">{tech}</div>
            <div style="flex:1; text-align:center; color:{COLOR_SCHEME['muted']}; font-size:0.85rem;">{due}</div>
            <div style="flex:1; text-align:right;">
                <span class="badge b-{color}">{status}</span>
            </div>
        </div>"""

    st.markdown(
        f"""<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
        {m_header}{m_rows}
        </div>""",
        unsafe_allow_html=True
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # LOG MAINTENANCE FORM
    # -------------------------------------------------------------------------
    section_title("Log Maintenance", "📋")

    with st.form("maintenance_form", clear_on_submit=True):
        fc1, fc2 = st.columns(2, gap="medium")
        with fc1:
            eq_name   = st.selectbox("Equipment", [e[0] for e in equipment])
            maint_type = st.selectbox("Maintenance Type", ["Routine Service", "Repair", "Inspection", "Replacement", "Calibration"])
        with fc2:
            technician = st.text_input("Technician Name", placeholder="e.g. John Smith")
            maint_date = st.date_input("Date Performed")
        cost   = st.number_input("Cost ($)", min_value=0.0, step=10.0, format="%.2f")
        notes  = st.text_area("Notes", placeholder="Describe the maintenance work performed...", height=80)
        if st.form_submit_button("Log Maintenance"):
            if technician:
                st.success(f"Maintenance logged for **{eq_name}** — {maint_type} on {maint_date} (${cost:.2f})")
            else:
                st.warning("Please enter a technician name.")

    spacer(24)
