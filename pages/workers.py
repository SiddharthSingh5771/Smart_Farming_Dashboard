# pages/workers.py
# Workers Page - Staff management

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


def page_workers():
    """Workers management page with attendance chart, task management, and scheduling."""

    page_title("Workers", "Staff Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # KPIs — All four in one HTML block for identical size & same row
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div style="display:flex;flex-direction:row;gap:16px;'
        f'margin-bottom:20px;align-items:stretch;">'

        # Card 1 — Active Workers
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Active Workers</div>'
        f'<div class="kpi">45</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">&#9650; +2 this month</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 2 — Avg Hours / Day
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Avg Hours / Day</div>'
        f'<div class="kpi">7.5 hrs</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">On Target</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 3 — Pending Tasks
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Pending Tasks</div>'
        f'<div class="kpi">12</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-amber">&#9660; -3 vs last week</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 4 — Safety Incidents
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Safety Incidents</div>'
        f'<div class="kpi">1</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">Low &#8211; Improving</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(10)

    # -------------------------------------------------------------------------
    # ATTENDANCE CHART & TASK COMPLETION
    # -------------------------------------------------------------------------
    ch1, ch2 = st.columns([1.4, 1], gap="medium")

    with ch1:
        # Compact standalone title card
        st.markdown(
            '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
            '<div class="card-title" style="margin:0;padding:0;">'
            'Attendance &#8211; Last 6 Weeks</div>'
            '</div>',
            unsafe_allow_html=True,
        )

        weeks = ["Wk 1", "Wk 2", "Wk 3", "Wk 4", "Wk 5", "Wk 6"]
        fig = go.Figure()
        fig.add_trace(go.Bar(
            name="Present", x=weeks, y=[42, 40, 44, 43, 41, 45],
            marker_color=COLOR_SCHEME["green"],
        ))
        fig.add_trace(go.Bar(
            name="Absent", x=weeks, y=[3, 5, 1, 2, 4, 0],
            marker_color=COLOR_SCHEME["red"],
        ))
        fig.update_layout(barmode="stack", legend=dict(orientation="h", y=1.12, x=0))
        st.plotly_chart(apply_dark_plotly(fig, 280), use_container_width=True)

    with ch2:
        # Compact standalone title card
        st.markdown(
            '<div class="card" style="padding:10px 14px;margin-bottom:8px;">'
            '<div class="card-title" style="margin:0;padding:0;">'
            'Task Completion Rate</div>'
            '</div>',
            unsafe_allow_html=True,
        )
        spacer(8)
        progress_bar("Irrigation Tasks",  92, "green")
        progress_bar("Harvesting Tasks",  74, "green")
        progress_bar("Planting Tasks",    55, "amber")
        progress_bar("Maintenance Tasks", 38, "amber")
        progress_bar("Record Keeping",    88, "blue")

    spacer(20)

    # -------------------------------------------------------------------------
    # TEAM DIRECTORY
    # -------------------------------------------------------------------------
    section_title("Team Members", "&#128119;")

    workers = [
        ("Maria Garcia",     "Field Supervisor",      "Active",   "green", "98%", "45"),
        ("John Smith",       "Equipment Operator",    "Active",   "green", "95%", "38"),
        ("Ahmed Hassan",     "Irrigation Specialist", "On Leave", "amber", "82%", "29"),
        ("Lisa Chen",        "Crop Analyst",          "Active",   "green", "97%", "41"),
        ("Carlos Rodriguez", "Livestock Manager",     "Active",   "green", "96%", "36"),
    ]

    # Build header row
    header_html = (
        f'<div style="display:flex;padding:8px 0;'
        f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
        f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
        f'font-weight:600;text-transform:uppercase;">'
        f'<div style="flex:3;">Name / Role</div>'
        f'<div style="flex:1;text-align:center;">Attendance</div>'
        f'<div style="flex:1;text-align:center;">Tasks Done</div>'
        f'<div style="flex:1;text-align:right;">Status</div>'
        f'</div>'
    )

    # Build data rows
    rows_html = ""
    for name, role, status, color, attendance, tasks in workers:
        initials = "".join(p[0] for p in name.split())
        rows_html += (
            f'<div style="display:flex;align-items:center;'
            f'padding:12px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
            f'<div style="flex:3;display:flex;align-items:center;gap:12px;">'
            f'<div style="width:38px;height:38px;'
            f'background:linear-gradient(135deg,#22c55e,#16a34a);'
            f'border-radius:50%;display:flex;align-items:center;'
            f'justify-content:center;font-weight:700;color:white;'
            f'font-size:0.85rem;flex-shrink:0;">{initials}</div>'
            f'<div>'
            f'<div style="font-weight:600;color:{COLOR_SCHEME["title"]};">{name}</div>'
            f'<div style="font-size:0.82rem;color:{COLOR_SCHEME["muted"]};">{role}</div>'
            f'</div>'
            f'</div>'
            f'<div style="flex:1;text-align:center;font-weight:600;'
            f'color:{COLOR_SCHEME["text"]};">{attendance}</div>'
            f'<div style="flex:1;text-align:center;'
            f'color:{COLOR_SCHEME["muted"]};">{tasks} tasks</div>'
            f'<div style="flex:1;text-align:right;">'
            f'<span class="badge b-{color}">{status}</span>'
            f'</div>'
            f'</div>'
        )

    # Single complete card
    st.markdown(
        f'<div class="card">{header_html}{rows_html}</div>',
        unsafe_allow_html=True,
    )

    spacer(20)

    # -------------------------------------------------------------------------
    # TASK ASSIGNMENT FORM
    # -------------------------------------------------------------------------
    section_title("Assign New Task", "&#128203;")

    with st.form("task_assign_form", clear_on_submit=True):
        fc1, fc2 = st.columns(2, gap="medium")
        with fc1:
            assignee   = st.selectbox("Assign To", [w[0] for w in workers])
            task_title = st.text_input("Task Title", placeholder="e.g. Irrigate Field B")
        with fc2:
            priority = st.selectbox("Priority", ["High", "Medium", "Low"])
            due_date = st.date_input("Due Date")

        description = st.text_area(
            "Description",
            placeholder="Details about the task...",
            height=80,
        )

        if st.form_submit_button("Assign Task"):
            if task_title:
                if "assigned_tasks" not in st.session_state:
                    st.session_state["assigned_tasks"] = []
                st.session_state["assigned_tasks"].append({
                    "task": task_title,
                    "assignee": assignee,
                    "priority": priority,
                    "due": str(due_date),
                    "description": description,
                    "status": "Pending",
                })
                st.success(
                    f"Task **{task_title}** assigned to **{assignee}** "
                    f"({priority} priority, due {due_date})"
                )
            else:
                st.warning("Please enter a task title.")

    spacer(20)

    # -------------------------------------------------------------------------
    # ACTIVE TASKS
    # -------------------------------------------------------------------------
    section_title("Active Tasks", "&#128204;")

    today = datetime.now()
    tasks_data = [
        ("Irrigate Field C",               "Ahmed Hassan",     "High",   (today + timedelta(days=1)).strftime("%b %d"),  "In Progress", "amber"),
        ("Harvest Wheat &#8211; Field B",  "Maria Garcia",     "High",   (today + timedelta(days=3)).strftime("%b %d"),  "Pending",     "gray"),
        ("Service Irrigation Pump",        "John Smith",       "Medium", (today + timedelta(days=4)).strftime("%b %d"),  "Pending",     "gray"),
        ("Livestock Health Check",         "Carlos Rodriguez", "High",   today.strftime("%b %d"),                        "In Progress", "amber"),
        ("Soil pH Report &#8211; Field E", "Lisa Chen",        "Low",    (today + timedelta(days=7)).strftime("%b %d"),  "Pending",     "gray"),
    ]
    priority_colors = {"High": "red", "Medium": "amber", "Low": "blue"}

    # Build header row
    t_header = (
        f'<div style="display:flex;padding:8px 0;'
        f'border-bottom:2px solid {COLOR_SCHEME["border"]};'
        f'font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
        f'font-weight:600;text-transform:uppercase;">'
        f'<div style="flex:2.5;">Task</div>'
        f'<div style="flex:1.5;">Assigned To</div>'
        f'<div style="flex:1;text-align:center;">Priority</div>'
        f'<div style="flex:1;text-align:center;">Due</div>'
        f'<div style="flex:1;text-align:right;">Status</div>'
        f'</div>'
    )

    # Build data rows
    t_rows = ""
    for task_name, person, priority, due, status, status_color in tasks_data:
        p_color = priority_colors.get(priority, "gray")
        t_rows += (
            f'<div style="display:flex;align-items:center;'
            f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
            f'<div style="flex:2.5;font-weight:600;'
            f'color:{COLOR_SCHEME["title"]};font-size:0.9rem;">{task_name}</div>'
            f'<div style="flex:1.5;color:{COLOR_SCHEME["muted"]};'
            f'font-size:0.85rem;">{person}</div>'
            f'<div style="flex:1;text-align:center;">'
            f'<span class="badge b-{p_color}">{priority}</span>'
            f'</div>'
            f'<div style="flex:1;text-align:center;'
            f'color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{due}</div>'
            f'<div style="flex:1;text-align:right;">'
            f'<span class="badge b-{status_color}">{status}</span>'
            f'</div>'
            f'</div>'
        )

    # Single complete card
    st.markdown(
        f'<div class="card">{t_header}{t_rows}</div>',
        unsafe_allow_html=True,
    )

    # Show tasks assigned this session
    if st.session_state.get("assigned_tasks"):
        spacer(12)
        section_title("Newly Assigned Tasks", "&#128204;")
        new_rows = ""
        for entry in reversed(st.session_state["assigned_tasks"]):
            p_color = priority_colors.get(entry["priority"], "gray")
            new_rows += (
                f'<div style="display:flex;align-items:center;'
                f'padding:10px 0;border-bottom:1px solid rgba(255,255,255,0.05);">'
                f'<div style="flex:2.5;font-weight:600;color:{COLOR_SCHEME["title"]};'
                f'font-size:0.9rem;">{entry["task"]}</div>'
                f'<div style="flex:1.5;color:{COLOR_SCHEME["muted"]};font-size:0.85rem;">{entry["assignee"]}</div>'
                f'<div style="flex:1;text-align:center;">'
                f'<span class="badge b-{p_color}">{entry["priority"]}</span></div>'
                f'<div style="flex:1;text-align:center;color:{COLOR_SCHEME["muted"]};'
                f'font-size:0.85rem;">{entry["due"]}</div>'
                f'<div style="flex:1;text-align:right;">'
                f'<span class="badge b-gray">Pending</span></div>'
                f'</div>'
            )
        st.markdown(
            f'<div class="card">{new_rows}</div>',
            unsafe_allow_html=True,
        )

    spacer(24)