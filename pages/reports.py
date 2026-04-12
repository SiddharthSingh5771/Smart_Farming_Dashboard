# pages/reports.py
# Reports Page - Analytics and insights

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
)


def page_reports():
    """
    Reports page.
    Displays report statistics and analytics.
    """

    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Reports", "Analytics &amp; Insights")
    spacer(10)

    # -------------------------------------------------------------------------
    # REPORT KPIs — All four in one HTML block for identical size & same row
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div style="display:flex;flex-direction:row;gap:16px;'
        f'margin-bottom:20px;align-items:stretch;">'

        # Card 1 — Crop Scans Run
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Crop Scans Run</div>'
        f'<div class="kpi">123</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">&#9650; +18% this month</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 2 — Yield Reports
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Yield Reports</div>'
        f'<div class="kpi">45</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-blue">4 seasons covered</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 3 — Disease Detections
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Disease Detections</div>'
        f'<div class="kpi">38</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-amber">&#9650; +5 this week</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        # Card 4 — Financial Reports
        f'<div class="card" style="flex:1;margin:0;min-width:0;'
        f'display:flex;flex-direction:column;justify-content:space-between;">'
        f'<div class="card-title">Financial Reports</div>'
        f'<div class="kpi">32</div>'
        f'<div style="margin-top:10px;">'
        f'<span class="badge b-green">YTD complete</span></div>'
        f'<div class="sub"></div>'
        f'</div>'

        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(10)

    # -------------------------------------------------------------------------
    # REPORT TYPES — All four in one HTML block for identical size & same row
    # -------------------------------------------------------------------------
    report_types = [
        ("&#128202;", "Yield Reports",       "45 reports"),
        ("&#128176;", "Financial Reports",   "32 reports"),
        ("&#127777;", "Weather Reports",     "28 reports"),
        ("&#128295;", "Maintenance Reports", "18 reports"),
    ]

    type_cards = ""
    for icon, title, count in report_types:
        type_cards += (
            f'<div class="card" style="flex:1;margin:0;min-width:0;'
            f'text-align:center;padding:25px 15px;'
            f'display:flex;flex-direction:column;'
            f'align-items:center;justify-content:center;">'
            f'<div style="font-size:2.5rem;margin-bottom:10px;">{icon}</div>'
            f'<div style="font-weight:600;color:{COLOR_SCHEME["title"]};'
            f'margin-bottom:5px;">{title}</div>'
            f'<div style="color:{COLOR_SCHEME["muted"]};'
            f'font-size:0.9rem;">{count}</div>'
            f'</div>'
        )

    st.markdown(
        f'<div style="display:flex;flex-direction:row;gap:16px;'
        f'margin-bottom:20px;align-items:stretch;">'
        f'{type_cards}'
        f'</div>',
        unsafe_allow_html=True,
    )

    spacer(24)

    # -------------------------------------------------------------------------
    # PLACEHOLDER
    # -------------------------------------------------------------------------
    st.markdown(
        f'<div class="card" style="text-align:center;padding:60px 20px;">'
        f'<div style="font-size:4rem;margin-bottom:15px;">&#128202;</div>'
        f'<div style="font-size:1.2rem;color:{COLOR_SCHEME["title"]};'
        f'margin-bottom:10px;">Reports Dashboard Coming Soon</div>'
        f'<div style="color:{COLOR_SCHEME["muted"]};">'
        f'Generate and download comprehensive farm reports</div>'
        f'</div>',
        unsafe_allow_html=True,
    )