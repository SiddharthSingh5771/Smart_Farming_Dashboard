# pages/livestock.py
# Livestock Page - Animal management

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card
)


def page_livestock():
    """
    Livestock management page.
    Displays animal count, health cases, births, and feed stock.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Livestock", "Animal Management")
    spacer(10)

    # -------------------------------------------------------------------------
    # LIVESTOCK KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")

    with k1:
        kpi_card(
            "Total Animals",
            "650",
            "Healthy population",
            "green",
            ""
        )

    with k2:
        kpi_card(
            "Health Cases",
            "15",
            "▲ +2 this month",
            "red",
            ""
        )

    with k3:
        kpi_card(
            "Births",
            "32",
            "▲ +10%",
            "green",
            ""
        )

    with k4:
        kpi_card(
            "Feed Stock",
            "4.5 Tons",
            "⚠ Low",
            "amber",
            ""
        )

    spacer(24)

    # -------------------------------------------------------------------------
    # LIVESTOCK CATEGORIES
    # -------------------------------------------------------------------------
    c1, c2, c3 = st.columns(3, gap="medium")

    with c1:
        st.markdown(
            f"""
            <div class="card" style="text-align:center; padding:30px 20px;">
                <div style="font-size:3rem; margin-bottom:10px;">🐄</div>
                <div style="font-size:1.5rem; font-weight:700; color:{COLOR_SCHEME['title']};">
                    245
                </div>
                <div style="color:{COLOR_SCHEME['muted']};">Cattle</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c2:
        st.markdown(
            f"""
            <div class="card" style="text-align:center; padding:30px 20px;">
                <div style="font-size:3rem; margin-bottom:10px;">🐑</div>
                <div style="font-size:1.5rem; font-weight:700; color:{COLOR_SCHEME['title']};">
                    320
                </div>
                <div style="color:{COLOR_SCHEME['muted']};">Sheep</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with c3:
        st.markdown(
            f"""
            <div class="card" style="text-align:center; padding:30px 20px;">
                <div style="font-size:3rem; margin-bottom:10px;">🐔</div>
                <div style="font-size:1.5rem; font-weight:700; color:{COLOR_SCHEME['title']};">
                    85
                </div>
                <div style="color:{COLOR_SCHEME['muted']};">Poultry</div>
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
            <div style="font-size:4rem; margin-bottom:15px;">🐄</div>
            <div style="font-size:1.2rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                Livestock Dashboard Coming Soon
            </div>
            <div style="color:{COLOR_SCHEME['muted']};">
                Track animal health, breeding, vaccination schedules, and feed management
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )