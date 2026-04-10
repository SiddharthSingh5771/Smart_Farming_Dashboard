# pages/finance.py
# Finance Page - Financial overview with cash flow and expenses

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    monthly_cashflow_chart,
    expense_breakdown_donut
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
            "$145,250",
            "▲ +12% vs Last Year",
            "green",
            ""
        )

    with k2:
        kpi_card(
            "Total Expenses (YTD)",
            "$82,400",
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
            "Accounts Receivable",
            "$12,500",
            "3 Invoices Pending",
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

    spacer(24)

    # -------------------------------------------------------------------------
    # ADDITIONAL FINANCE CONTENT (PLACEHOLDER)
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="text-align:center; padding:40px 20px;">
            <div style="font-size:3rem; margin-bottom:15px;">💰</div>
            <div style="font-size:1.1rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                More Financial Tools Coming Soon
            </div>
            <div style="color:{COLOR_SCHEME['muted']};">
                Invoice management, budget planning, and financial forecasting
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )