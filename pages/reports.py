# pages/reports.py
# Reports Page - Analytics and insights

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card
)


def page_reports():
    """
    Reports page.
    Displays report statistics and analytics.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Reports", "Analytics & Insights")
    spacer(10)

    # -------------------------------------------------------------------------
    # REPORT KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")

    with k1:
        kpi_card(
            "Total Reports",
            "1,250",
            "▲ +15%",
            "green",
            ""
        )

    with k2:
        kpi_card(
            "Avg Size",
            "2.4 MB",
            "Optimized",
            "gray",
            ""
        )

    with k3:
        kpi_card(
            "Active Users",
            "18",
            "▲ +3",
            "green",
            ""
        )

    with k4:
        kpi_card(
            "Server Load",
            "24%",
            "Healthy",
            "green",
            ""
        )

    spacer(24)

    # -------------------------------------------------------------------------
    # REPORT TYPES
    # -------------------------------------------------------------------------
    c1, c2, c3, c4 = st.columns(4, gap="medium")

    report_types = [
        ("📊", "Yield Reports", "45 reports"),
        ("💰", "Financial Reports", "32 reports"),
        ("🌡️", "Weather Reports", "28 reports"),
        ("🔧", "Maintenance Reports", "18 reports")
    ]

    for col, (icon, title, count) in zip([c1, c2, c3, c4], report_types):
        with col:
            st.markdown(
                f"""
                <div class="card" style="text-align:center; padding:25px 15px;">
                    <div style="font-size:2.5rem; margin-bottom:10px;">{icon}</div>
                    <div style="font-weight:600; color:{COLOR_SCHEME['title']}; margin-bottom:5px;">
                        {title}
                    </div>
                    <div style="color:{COLOR_SCHEME['muted']}; font-size:0.9rem;">{count}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    spacer(24)

    # -------------------------------------------------------------------------
    # PLACEHOLDER FOR FUTURE CONTENT
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="text-align:center; padding:60px 20px;">
            <div style="font-size:4rem; margin-bottom:15px;">📊</div>
            <div style="font-size:1.2rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                Reports Dashboard Coming Soon
            </div>
            <div style="color:{COLOR_SCHEME['muted']};">
                Generate and download comprehensive farm reports
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )