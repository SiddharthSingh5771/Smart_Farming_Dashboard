# pages/finance.py
# Finance Page - Financial overview with cash flow and expenses

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    monthly_cashflow_chart,
    expense_breakdown_donut,
    recent_transactions_card,
)


def page_finance():
    """
    Finance page with cash flow and expense breakdown.
    Displays financial KPIs, monthly cash flow chart, and expense breakdown.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Finance", "Financial Overview")
    spacer(10)

    # -------------------------------------------------------------------------
    # FINANCIAL KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")

    with k1:
        kpi_card(
            "Total Revenue (YTD)",
            "₹1.21 Cr",
            "▲ +12% vs Last Year",
            "green",
            ""
        )

    with k2:
        kpi_card(
            "Total Expenses (YTD)",
            "₹68.7L",
            "▲ +5% due to fertilizer costs",
            "red",
            ""
        )

    with k3:
        kpi_card(
            "Net Profit Margin",
            "43.2%",
            "Healthy Range",
            "green",
            ""
        )

    with k4:
        kpi_card(
            "Pending Receivables",
            "₹1.04L",
            "3 Mandi payments pending",
            "gray",
            ""
        )

    spacer(14)

    # -------------------------------------------------------------------------
    # CHARTS SECTION
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([1.8, 1], gap="large")

    with c1:
        monthly_cashflow_chart()

    with c2:
        expense_breakdown_donut()

    spacer(20)

    # -------------------------------------------------------------------------
    # RECENT TRANSACTIONS
    # -------------------------------------------------------------------------
    recent_transactions_card()

    spacer(20)

    # -------------------------------------------------------------------------
    # FINANCIAL SUMMARY CARDS
    # -------------------------------------------------------------------------
    s1, s2, s3 = st.columns(3, gap="large")

    with s1:
        st.markdown(
            f'<div class="card" style="text-align:center;padding:25px 15px;">'
            f'<div style="font-size:2rem;margin-bottom:8px;">&#127982;</div>'
            f'<div style="font-weight:600;color:{COLOR_SCHEME["title"]};'
            f'margin-bottom:4px;">MSP Revenue</div>'
            f'<div style="font-size:1.4rem;font-weight:800;'
            f'color:{COLOR_SCHEME["green"]};">&#8377;78.5L</div>'
            f'<div style="font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
            f'margin-top:4px;">Wheat + Rice at MSP rates</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with s2:
        st.markdown(
            f'<div class="card" style="text-align:center;padding:25px 15px;">'
            f'<div style="font-size:2rem;margin-bottom:8px;">&#127793;</div>'
            f'<div style="font-weight:600;color:{COLOR_SCHEME["title"]};'
            f'margin-bottom:4px;">Govt Subsidies (YTD)</div>'
            f'<div style="font-size:1.4rem;font-weight:800;'
            f'color:{COLOR_SCHEME["blue"]};">&#8377;1.85L</div>'
            f'<div style="font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
            f'margin-top:4px;">PM-KISAN + State subsidy</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    with s3:
        st.markdown(
            f'<div class="card" style="text-align:center;padding:25px 15px;">'
            f'<div style="font-size:2rem;margin-bottom:8px;">&#128179;</div>'
            f'<div style="font-weight:600;color:{COLOR_SCHEME["title"]};'
            f'margin-bottom:4px;">KCC Loan Outstanding</div>'
            f'<div style="font-size:1.4rem;font-weight:800;'
            f'color:{COLOR_SCHEME["amber"]};">&#8377;3.20L</div>'
            f'<div style="font-size:0.8rem;color:{COLOR_SCHEME["muted"]};'
            f'margin-top:4px;">Kisan Credit Card @ 4% p.a.</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    spacer(20)

    # -------------------------------------------------------------------------
    # PLACEHOLDER FOR FUTURE TOOLS
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="text-align:center; padding:40px 20px;">
            <div style="font-size:3rem; margin-bottom:15px;">💰</div>
            <div style="font-size:1.1rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                More Financial Tools Coming Soon
            </div>
            <div style="color:{COLOR_SCHEME['muted']};">
                GST invoicing, PM-KISAN tracking, MSP calculator, and Kisan Credit Card management
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )