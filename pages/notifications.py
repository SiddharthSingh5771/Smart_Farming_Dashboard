# pages/notifications.py
# Notifications Page - Alerts and updates

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    notification_item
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
        f"<div style='font-size:0.9rem; color:{COLOR_SCHEME['muted']}; margin-bottom:10px;'>Today</div>",
        unsafe_allow_html=True
    )

    today_notifications = [
        ("📋", "New Harvest Report", "Report for Sep 18 ready for review", "10:30 AM", "New", "green"),
        ("💧", "Low Water Alert", "Field 2 irrigation system running low", "9:45 AM", "Alert", "amber"),
        ("💬", "New Message", "Maria sent you a message about irrigation", "8:20 AM", "Unread", "blue"),
    ]

    for icon, title, msg, time_str, badge_text, badge_kind in today_notifications:
        notification_item(icon, title, msg, time_str, badge_text, badge_kind)

    spacer(20)

    # -------------------------------------------------------------------------
    # YESTERDAY'S NOTIFICATIONS
    # -------------------------------------------------------------------------
    st.markdown(
        f"<div style='font-size:0.9rem; color:{COLOR_SCHEME['muted']}; margin-bottom:10px;'>Yesterday</div>",
        unsafe_allow_html=True
    )

    yesterday_notifications = [
        ("🔧", "Maintenance Overdue", "Tractor service due - Schedule immediately", "Yesterday", "Critical", "red"),
        ("🌧️", "Weather Warning", "Heavy rain expected tomorrow morning", "Yesterday", "Warning", "amber"),
        ("✅", "Task Completed", "Field 3 harvesting completed successfully", "Yesterday", "Done", "green"),
    ]

    for icon, title, msg, time_str, badge_text, badge_kind in yesterday_notifications:
        notification_item(icon, title, msg, time_str, badge_text, badge_kind)

    spacer(20)

    # -------------------------------------------------------------------------
    # OLDER NOTIFICATIONS
    # -------------------------------------------------------------------------
    st.markdown(
        f"<div style='font-size:0.9rem; color:{COLOR_SCHEME['muted']}; margin-bottom:10px;'>This Week</div>",
        unsafe_allow_html=True
    )

    older_notifications = [
        ("📦", "Inventory Update", "Fertilizer stock restocked successfully", "Sep 14", "Info", "blue"),
        ("⚙️", "System Update", "Dashboard updated to version 2.1", "Sep 13", "Info", "gray"),
        ("👷", "New Worker Added", "Carlos Rodriguez joined the team", "Sep 12", "New", "green"),
    ]

    for icon, title, msg, time_str, badge_text, badge_kind in older_notifications:
        notification_item(icon, title, msg, time_str, badge_text, badge_kind)

    spacer(20)

    # -------------------------------------------------------------------------
    # ACTION BUTTONS
    # -------------------------------------------------------------------------
    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        if st.button("🗑️ Clear All Notifications", use_container_width=True):
            st.success("All notifications cleared!")

    spacer(10)

    with col2:
        if st.button("✅ Mark All as Read", use_container_width=True):
            st.success("All notifications marked as read!")