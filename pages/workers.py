# pages/workers.py
# Workers Page - Staff management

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


def page_workers():
    """Workers management page with attendance chart, task management, and scheduling."""
    page_title("Workers", "Staff Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")
    with k1:
        kpi_card("Active Workers",    "45",     "▲ +2 this month",      "green", "")
    with k2:
        kpi_card("Avg Hours / Day",   "7.5 hrs","On Target",            "green", "")
    with k3:
        kpi_card("Pending Tasks",     "12",     "▼ -3 vs last week",    "amber", "")
    with k4:
        kpi_card("Safety Incidents",  "1",      "Low – Improving",      "green", "")

    spacer(20)

    # -------------------------------------------------------------------------
    # ATTENDANCE CHART & TASK COMPLETION
    # -------------------------------------------------------------------------
    ch1, ch2 = st.columns([1.4, 1], gap="medium")

    with ch1:
        st.markdown(
            """<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title'>Attendance – Last 6 Weeks</div>
            </div>""",
            unsafe_allow_html=True
        )
        weeks = ["Wk 1", "Wk 2", "Wk 3", "Wk 4", "Wk 5", "Wk 6"]
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Present", x=weeks, y=[42, 40, 44, 43, 41, 45], marker_color=COLOR_SCHEME["green"]))
        fig.add_trace(go.Bar(name="Absent",  x=weeks, y=[3, 5, 1, 2, 4, 0],       marker_color=COLOR_SCHEME["red"]))
        fig.update_layout(barmode="stack", legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(apply_dark_plotly(fig, 280), use_container_width=True)

    with ch2:
        st.markdown(
            """<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title'>Task Completion Rate</div>
            </div>""",
            unsafe_allow_html=True
        )
        spacer(8)
        progress_bar("Irrigation Tasks",  92, "green")
        progress_bar("Harvesting Tasks",  74, "green")
        progress_bar("Planting Tasks",    55, "amber")
        progress_bar("Maintenance Tasks", 38, "amber")
        progress_bar("Record Keeping",    88, "blue")

    spacer(20)

    # -------------------------------------------------------------------------
    # TEAM DIRECTORY  (pure HTML – single call, no orphan div)
    # -------------------------------------------------------------------------
    section_title("Team Members", "👷")

    workers = [
        ("Maria Garcia",     "Field Supervisor",      "Active",   "green",  "98%", "45"),
        ("John Smith",       "Equipment Operator",    "Active",   "green",  "95%", "38"),
        ("Ahmed Hassan",     "Irrigation Specialist", "On Leave", "amber",  "82%", "29"),
        ("Lisa Chen",        "Crop Analyst",          "Active",   "green",  "97%", "41"),
        ("Carlos Rodriguez", "Livestock Manager",     "Active",   "green",  "96%", "36"),
    ]

    header_html = f"""
    <div style="display:flex; padding:8px 0; border-bottom:2px solid {COLOR_SCHEME['border']};
        font-size:0.8rem; color:{COLOR_SCHEME['muted']}; font-weight:600; text-transform:uppercase;">
        <div style="flex:3;">Name / Role</div>
        <div style="flex:1; text-align:center;">Attendance</div>
        <div style="flex:1; text-align:center;">Tasks Done</div>
        <div style="flex:1; text-align:right;">Status</div>
    </div>"""

    rows_html = ""
    for name, role, status, color, attendance, tasks in workers:
        badge_cls = f"b-{color}"
        initials = "".join(p[0] for p in name.split())
        rows_html += f"""
        <div style="display:flex; align-items:center;
            padding:12px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
            <div style="flex:3; display:flex; align-items:center; gap:12px;">
                <div style="width:38px; height:38px;
                    background:linear-gradient(135deg,#22c55e,#16a34a);
                    border-radius:50%; display:flex; align-items:center;
                    justify-content:center; font-weight:700; color:white;
                    font-size:0.85rem; flex-shrink:0;">{initials}</div>
                <div>
                    <div style="font-weight:600; color:{COLOR_SCHEME['title']};">{name}</div>
                    <div style="font-size:0.82rem; color:{COLOR_SCHEME['muted']};">{role}</div>
                </div>
            </div>
            <div style="flex:1; text-align:center; font-weight:600;
                color:{COLOR_SCHEME['text']};">{attendance}</div>
            <div style="flex:1; text-align:center; color:{COLOR_SCHEME['muted']};">{tasks} tasks</div>
            <div style="flex:1; text-align:right;">
                <span class="badge {badge_cls}">{status}</span>
            </div>
        </div>"""

    st.markdown(
        f"""<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
        {header_html}{rows_html}
        </div>""",
        unsafe_allow_html=True
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # TASK ASSIGNMENT FORM
    # -------------------------------------------------------------------------
    section_title("Assign New Task", "📋")

    with st.form("task_assign_form", clear_on_submit=True):
        fc1, fc2 = st.columns(2, gap="medium")
        with fc1:
            assignee   = st.selectbox("Assign To", [w[0] for w in workers])
            task_title = st.text_input("Task Title", placeholder="e.g. Irrigate Field B")
        with fc2:
            priority = st.selectbox("Priority", ["High", "Medium", "Low"])
            due_date = st.date_input("Due Date")
        description = st.text_area("Description", placeholder="Details about the task...", height=80)
        if st.form_submit_button("Assign Task"):
            if task_title:
                st.success(f"Task **{task_title}** assigned to **{assignee}** ({priority} priority, due {due_date})")
            else:
                st.warning("Please enter a task title.")

    spacer(20)

    # -------------------------------------------------------------------------
    # ACTIVE TASKS  (pure HTML – single call)
    # -------------------------------------------------------------------------
    section_title("Active Tasks", "📌")

    tasks_data = [
        ("Irrigate Field C",         "Ahmed Hassan",     "High",   "Oct 12", "In Progress", "amber"),
        ("Harvest Wheat – Field B",  "Maria Garcia",     "High",   "Oct 14", "Pending",     "gray"),
        ("Service Irrigation Pump",  "John Smith",       "Medium", "Oct 15", "Pending",     "gray"),
        ("Livestock Health Check",   "Carlos Rodriguez", "High",   "Oct 11", "In Progress", "amber"),
        ("Soil pH Report – Field E", "Lisa Chen",        "Low",    "Oct 18", "Pending",     "gray"),
    ]
    priority_colors = {"High": "red", "Medium": "amber", "Low": "blue"}

    t_header = f"""
    <div style="display:flex; padding:8px 0; border-bottom:2px solid {COLOR_SCHEME['border']};
        font-size:0.8rem; color:{COLOR_SCHEME['muted']}; font-weight:600; text-transform:uppercase;">
        <div style="flex:2.5;">Task</div>
        <div style="flex:1.5;">Assigned To</div>
        <div style="flex:1; text-align:center;">Priority</div>
        <div style="flex:1; text-align:center;">Due</div>
        <div style="flex:1; text-align:right;">Status</div>
    </div>"""

    t_rows = ""
    for task_name, person, priority, due, status, status_color in tasks_data:
        p_color = priority_colors.get(priority, "gray")
        t_rows += f"""
        <div style="display:flex; align-items:center;
            padding:10px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
            <div style="flex:2.5; font-weight:600; color:{COLOR_SCHEME['title']}; font-size:0.9rem;">{task_name}</div>
            <div style="flex:1.5; color:{COLOR_SCHEME['muted']}; font-size:0.85rem;">{person}</div>
            <div style="flex:1; text-align:center;">
                <span class="badge b-{p_color}">{priority}</span>
            </div>
            <div style="flex:1; text-align:center; color:{COLOR_SCHEME['muted']}; font-size:0.85rem;">{due}</div>
            <div style="flex:1; text-align:right;">
                <span class="badge b-{status_color}">{status}</span>
            </div>
        </div>"""

    st.markdown(
        f"""<div class='card' style='padding:12px 16px; margin-bottom:10px;'>
        {t_header}{t_rows}
        </div>""",
        unsafe_allow_html=True
    )
    spacer(24)
