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
    Displays all alerts, updates, and notifications with working filter buttons.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Notifications", "Alerts & Updates")
    spacer(10)

    # -------------------------------------------------------------------------
    # ALL NOTIFICATIONS DATA
    # -------------------------------------------------------------------------
    all_notifications = {
        "Today": [
            ("📋", "New Harvest Report", "This week's mandi report is ready for review",          "10:30 AM", "New",    "green",  "New"),
            ("💧", "Low Water Alert",    "Field 2 ki borewell water level kam ho raha hai",         "9:45 AM",  "Alert",  "amber",  "Alerts"),
            ("💬", "New Message",        "Priya ne irrigation ke baare mein message bheja hai",     "8:20 AM",  "Unread", "blue",   "Messages"),
        ],
        "Yesterday": [
            ("🔧", "Maintenance Overdue",  "Tractor ki servicing baaki hai — turant schedule karein", "Yesterday","Critical","red",   "Alerts"),
            ("🌧️", "Weather Warning",      "Kal subah bhaari baarish ki sambhavna hai",               "Yesterday","Warning", "amber",  "Alerts"),
            ("✅", "Task Completed",       "Field 3 ki katai safaltapoorvak ho gayi",                  "Yesterday","Done",    "green",  "Completed"),
        ],
        "This Week": [
            ("📦", "Inventory Update", "DAP aur Urea ka stock bharaa gaya hai",                  "3 days ago","Info",  "blue",   "New"),
            ("⚙️", "System Update",    "Dashboard ka latest version update ho gaya hai",           "4 days ago","Info",  "gray",   "New"),
            ("👷", "New Worker Added", "Suresh Yadav team mein shamil ho gaye hain",              "5 days ago","New",   "green",  "New"),
        ],
    }

    # -------------------------------------------------------------------------
    # FILTER BUTTONS
    # -------------------------------------------------------------------------
    if "notif_filter" not in st.session_state:
        st.session_state["notif_filter"] = "All"
    if "notifs_cleared" not in st.session_state:
        st.session_state["notifs_cleared"] = False
    if "notifs_read" not in st.session_state:
        st.session_state["notifs_read"] = False

    c1, c2, c3, c4 = st.columns(4, gap="small")
    filters = [("🔔 All", "All"), ("⚠️ Alerts", "Alerts"), ("💬 Messages", "Messages"), ("✅ Completed", "Completed")]
    for col, (label, key) in zip([c1, c2, c3, c4], filters):
        with col:
            if st.button(label, use_container_width=True, key=f"filter_{key}"):
                st.session_state["notif_filter"] = key
                st.session_state["notifs_cleared"] = False

    active_filter = st.session_state["notif_filter"]

    spacer(15)

    # -------------------------------------------------------------------------
    # RENDER FILTERED NOTIFICATIONS
    # -------------------------------------------------------------------------
    if st.session_state["notifs_cleared"]:
        st.markdown(
            f'<div style="text-align:center;padding:40px 20px;'
            f'color:{COLOR_SCHEME["muted"]};">No notifications to display.</div>',
            unsafe_allow_html=True,
        )
    else:
        for section, items in all_notifications.items():
            filtered = [
                item for item in items
                if active_filter == "All" or item[7] == active_filter
            ]
            if not filtered:
                continue

            st.markdown(
                f"<div style='font-size:0.9rem; color:{COLOR_SCHEME['muted']}; margin-bottom:10px;'>{section}</div>",
                unsafe_allow_html=True,
            )
            for icon, title, msg, time_str, badge_text, badge_kind, _cat in filtered:
                # Dim already-read notifications
                if st.session_state["notifs_read"]:
                    badge_text = "Read"
                    badge_kind = "gray"
                notification_item(icon, title, msg, time_str, badge_text, badge_kind)
            spacer(20)

    # -------------------------------------------------------------------------
    # ACTION BUTTONS
    # -------------------------------------------------------------------------
    col1, col2, col3 = st.columns([1, 1, 1])

    with col2:
        if st.button("🗑️ Clear All Notifications", use_container_width=True):
            st.session_state["notifs_cleared"] = True
            st.session_state["notifs_read"] = False
            st.rerun()

    spacer(10)

    with col2:
        if st.button("✅ Mark All as Read", use_container_width=True):
            st.session_state["notifs_read"] = True
            st.rerun()