# pages/equipments.py
# Equipment Page - Machinery and tools management

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    kpi_card,
    progress_bar
)


def page_equipments():
    """
    Equipment management page.
    Displays equipment inventory and maintenance status.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Equipment", "Machinery & Tools")
    spacer(10)

    # -------------------------------------------------------------------------
    # EQUIPMENT KPIs
    # -------------------------------------------------------------------------
    k1, k2, k3, k4 = st.columns(4, gap="large")

    with k1:
        kpi_card(
            "Total Units",
            "120",
            "▲ +5",
            "green",
            ""
        )

    with k2:
        kpi_card(
            "Active",
            "95",
            "Operational",
            "green",
            ""
        )

    with k3:
        kpi_card(
            "Maintenance",
            "10",
            "Scheduled",
            "amber",
            ""
        )

    with k4:
        kpi_card(
            "Service Due",
            "3",
            "Critical",
            "red",
            ""
        )

    spacer(24)

    # -------------------------------------------------------------------------
    # EQUIPMENT LIST
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([1.5, 1], gap="medium")

    with c1:
        st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:0;'>🚜 Equipment Status</div>
        </div>
        """,
        unsafe_allow_html=True
        )

        equipment = [
            ("Tractor - John Deere", "Operational", "green", "85%"),
            ("Harvester - Case IH", "Operational", "green", "72%"),
            ("Irrigation Pump #1", "Maintenance", "amber", "45%"),
            ("Sprayer - Hardi", "Operational", "green", "90%"),
            ("Tractor - Kubota", "Service Due", "red", "15%"),
        ]

        for name, status, color, fuel in equipment:
            badge_class = f"b-{color}"
            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; align-items:center;
                            padding:12px 0; border-bottom:1px solid rgba(255,255,255,0.05);">
                    <div>
                        <div style="font-weight:600; color:{COLOR_SCHEME['title']};">{name}</div>
                        <div style="font-size:0.85rem; color:{COLOR_SCHEME['muted']};">Fuel: {fuel}</div>
                    </div>
                    <span class="badge {badge_class}">{status}</span>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown(
        """
        <div class='card' style='padding:12px 16px; margin-bottom:10px;'>
            <div class='card-title' style='margin-bottom:12px;'>⛽ Fuel Levels</div>
        """,
        unsafe_allow_html=True
    )

        progress_bar("Diesel Tank", 65, "green")
        progress_bar("Petrol Tank", 40, "amber")
        progress_bar("Lubricants", 80, "blue")

        st.markdown("</div>", unsafe_allow_html=True)

    spacer(24)

    # -------------------------------------------------------------------------
    # PLACEHOLDER FOR FUTURE CONTENT
    # -------------------------------------------------------------------------
    st.markdown(
        f"""
        <div class="card" style="text-align:center; padding:40px 20px;">
            <div style="font-size:3rem; margin-bottom:15px;">🚜</div>
            <div style="font-size:1.1rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                More Equipment Features Coming Soon
            </div>
            <div style="color:{COLOR_SCHEME['muted']};">
                Maintenance scheduling, usage tracking, and cost analysis
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )