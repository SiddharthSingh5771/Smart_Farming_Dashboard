# pages/workers.py
# Workers Page - Staff management

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card
)


def page_workers():
    """
    Workers management page.
    Displays worker statistics and task management.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Workers", "Staff Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # WORKER KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")

    with k1:
        kpi_card(
            "Active Workers",
            "45",
            "▲ +2",
            "green",
            ""
        )

    with k2:
        kpi_card(
            "Avg Hours",
            "7.5 Hrs",
            "On Target",
            "green",
            ""
        )

    with k3:
        kpi_card(
            "Pending Tasks",
            "12",
            "▼ -3",
            "amber",
            ""
        )

    with k4:
        kpi_card(
            "Safety Incidents",
            "1",
            "Low",
            "green",
            ""
        )

    spacer(24)

    # -------------------------------------------------------------------------
    # WORKER LIST
    # -------------------------------------------------------------------------
    st.markdown(
        f"""<div class="card"><div class="card-title">👷 Team Members</div>""",
        unsafe_allow_html=True
    )

    workers = [
        ("Maria Garcia", "Field Supervisor", "Active", "green"),
        ("John Smith", "Equipment Operator", "Active", "green"),
        ("Ahmed Hassan", "Irrigation Specialist", "On Leave", "amber"),
        ("Lisa Chen", "Crop Analyst", "Active", "green"),
        ("Carlos Rodriguez", "Livestock Manager", "Active", "green"),
    ]

    for name, role, status, color in workers:
        badge_class = f"b-{color}"
        st.markdown(
            f"""
            <div style="display:flex; justify-content:space-between; align-items:center;
                        padding:12px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
                <div style="display:flex; align-items:center; gap:12px;">
                    <div style="width:40px; height:40px; background:linear-gradient(135deg, #22c55e, #16a34a);
                                border-radius:50%; display:flex; align-items:center; justify-content:center;
                                font-weight:600; color:white; font-size:0.9rem;">
                        {name[0]}
                    </div>
                    <div>
                        <div style="font-weight:600; color:{COLOR_SCHEME['title']};">{name}</div>
                        <div style="font-size:0.85rem; color:{COLOR_SCHEME['muted']};">{role}</div>
                    </div>
                </div>
                <span class="badge {badge_class}">{status}</span>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("</div>", unsafe_allow_html=True)

    spacer(24)

    # -------------------------------------------------------------------------
    # PLACEHOLDER FOR FUTURE CONTENT
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="text-align:center; padding:40px 20px;">
            <div style="font-size:3rem; margin-bottom:15px;">👷</div>
            <div style="font-size:1.1rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                More Worker Features Coming Soon
            </div>
            <div style="color:{COLOR_SCHEME['muted']};">
                Task assignment, scheduling, and payroll management
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )