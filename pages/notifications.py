# pages/notifications.py
# Notifications Page - Alerts and updates

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    notification_item,
)


def page_notifications():
    """
    Notifications page.
    Displays all alerts, updates, and notifications.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Notifications", "Alerts & Updates")
    spacer(10)

    # -------------------------------------------------------------------------
    # SUMMARY STATS
    # -------------------------------------------------------------------------
    s1, s2, s3, s4 = st.columns(4, gap="medium")
    summary = [
        (s1, "🔔", "9",  "Total",    "b-gray"),
        (s2, "⚠️", "3",  "Alerts",   "b-red"),
        (s3, "💬", "2",  "Messages", "b-blue"),
        (s4, "✅", "4",  "Completed","b-green"),
    ]
    for col, icon, val, label, badge in summary:
        with col:
            st.markdown(
                f"""
                <div class="card" style="text-align:center; padding:16px 10px;">
                    <div style="font-size:1.4rem;">{icon}</div>
                    <div style="font-size:1.6rem; font-weight:800;
                                color:{COLOR_SCHEME['title']}; margin:4px 0;">{val}</div>
                    <div style="font-size:0.78rem; color:{COLOR_SCHEME['muted']};">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    spacer(16)

    # -------------------------------------------------------------------------
    # NOTIFICATION FILTERS
    # -------------------------------------------------------------------------
    c1, c2, c3, c4 = st.columns(4, gap="small")

    with c1:
        st.button("🔔 All", use_container_width=True)
    with c2:
        st.button("⚠️ Alerts", use_container_width=True)
    with c3:
        st.button("💬 Messages", use_container_width=True)
    with c4:
        st.button("✅ Completed", use_container_width=True)

    spacer(15)

    # -------------------------------------------------------------------------
    # TODAY'S NOTIFICATIONS
    # -------------------------------------------------------------------------
    st.markdown(
        f"<div style='font-size:0.9rem; font-weight:600; color:{COLOR_SCHEME['title']}; "
        f"margin-bottom:10px; padding-bottom:6px; border-bottom:1px solid {COLOR_SCHEME['border']};'>"
        f"📅 Today</div>",
        unsafe_allow_html=True,
    )

    today_notifications = [
        # (icon, title, message, time_str, badge_text, badge_kind)
        ("📋", "New Harvest Report",  "Report for Sep 18 is ready for review",          "10:30 AM", "New",    "blue"),
        ("💧", "Low Water Alert",     "Field 2 irrigation system is running low",        "9:45 AM",  "Alert",  "red"),
        ("💬", "New Message",         "Maria sent you a message about irrigation",       "8:20 AM",  "Unread", "green"),
    ]

    for icon, title, msg, time_str, badge_text, badge_kind in today_notifications:
        notification_item(icon, title, msg, time_str, badge_text, badge_kind)

    spacer(20)

    # -------------------------------------------------------------------------
    # YESTERDAY'S NOTIFICATIONS
    # -------------------------------------------------------------------------
    st.markdown(
        f"<div style='font-size:0.9rem; font-weight:600; color:{COLOR_SCHEME['title']}; "
        f"margin-bottom:10px; padding-bottom:6px; border-bottom:1px solid {COLOR_SCHEME['border']};'>"
        f"📅 Yesterday</div>",
        unsafe_allow_html=True,
    )

    yesterday_notifications = [
        ("🔧", "Maintenance Overdue", "Tractor service is due — schedule immediately",  "Yesterday", "Critical",  "red"),
        ("🌧️", "Weather Warning",    "Heavy rain expected tomorrow morning",            "Yesterday", "Warning",   "amber"),
        ("✅", "Task Completed",      "Field 3 harvesting completed successfully",       "Yesterday", "Done",      "green"),
    ]

    for icon, title, msg, time_str, badge_text, badge_kind in yesterday_notifications:
        notification_item(icon, title, msg, time_str, badge_text, badge_kind)

    spacer(20)

    # -------------------------------------------------------------------------
    # THIS WEEK'S NOTIFICATIONS
    # -------------------------------------------------------------------------
    st.markdown(
        f"<div style='font-size:0.9rem; font-weight:600; color:{COLOR_SCHEME['title']}; "
        f"margin-bottom:10px; padding-bottom:6px; border-bottom:1px solid {COLOR_SCHEME['border']};'>"
        f"📅 This Week</div>",
        unsafe_allow_html=True,
    )

    older_notifications = [
        ("📦", "Inventory Update",  "Fertilizer stock restocked successfully",  "Sep 14", "Info",  "blue"),
        ("⚙️", "System Update",    "Dashboard updated to version 2.1",          "Sep 13", "Info",  "gray"),
        ("👷", "New Worker Added",  "Carlos Rodriguez joined the team",          "Sep 12", "New",   "green"),
    ]

    for icon, title, msg, time_str, badge_text, badge_kind in older_notifications:
        notification_item(icon, title, msg, time_str, badge_text, badge_kind)

    spacer(24)

    # -------------------------------------------------------------------------
    # ACTION BUTTONS
    # -------------------------------------------------------------------------
    _, col_center, _ = st.columns([1, 1, 1])

    with col_center:
        if st.button("🗑️ Clear All Notifications", use_container_width=True):
            st.success("All notifications cleared!")

    spacer(8)

    _, col_center2, _ = st.columns([1, 1, 1])

    with col_center2:
        if st.button("✅ Mark All as Read", use_container_width=True):
            st.success("All notifications marked as read!")
