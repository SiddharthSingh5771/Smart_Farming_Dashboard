# pages/messages.py
# Messages Page - Communication center

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    section_title,
)


def page_messages():
    """Messages page with inbox contacts and quick compose form."""

    page_title("Messages", "Communication Center")
    spacer(10)

    # -------------------------------------------------------------------------
    # INBOX + CHAT PANEL
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([1, 2], gap="medium")

    contacts = [
        ("Maria Garcia", "Irrigation update needed",    "2m ago",    True),
        ("John Smith",   "Equipment ready for pickup",  "1h ago",    False),
        ("Ahmed Hassan", "Leave request submitted",     "3h ago",    True),
        ("Lisa Chen",    "Crop report attached",        "Yesterday", False),
        ("Carlos R.",    "Livestock health check done", "Yesterday", False),
    ]

    with c1:
        # Build all inbox rows as one clean string
        inbox_rows = ""
        for name, preview, time, unread in contacts:
            weight   = "700" if unread else "400"
            initials = "".join(p[0] for p in name.split()[:2])

            dot_html = (
                f'<span style="width:8px;height:8px;'
                f'background:{COLOR_SCHEME["green"]};border-radius:50%;'
                f'display:inline-block;flex-shrink:0;"></span>'
                if unread else
                f'<span style="width:8px;height:8px;'
                f'display:inline-block;flex-shrink:0;"></span>'
            )

            inbox_rows += (
                f'<div style="display:flex;align-items:center;gap:10px;'
                f'padding:11px 0;border-bottom:1px solid rgba(255,255,255,0.05);'
                f'cursor:pointer;">'
                f'{dot_html}'
                f'<div style="width:36px;height:36px;border-radius:50%;flex-shrink:0;'
                f'background:linear-gradient(135deg,#22c55e,#16a34a);'
                f'display:flex;align-items:center;justify-content:center;'
                f'font-weight:700;color:white;font-size:0.8rem;">{initials}</div>'
                f'<div style="flex:1;min-width:0;">'
                f'<div style="font-weight:{weight};color:{COLOR_SCHEME["title"]};'
                f'font-size:0.9rem;">{name}</div>'
                f'<div style="font-size:0.78rem;color:{COLOR_SCHEME["muted"]};'
                f'white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">{preview}</div>'
                f'</div>'
                f'<div style="font-size:0.72rem;color:{COLOR_SCHEME["muted"]};'
                f'flex-shrink:0;">{time}</div>'
                f'</div>'
            )

        # Single complete card — no unclosed divs
        st.markdown(
            f'<div class="card">'
            f'<div class="card-header">Inbox</div>'
            f'{inbox_rows}'
            f'</div>',
            unsafe_allow_html=True,
        )

    with c2:
        # Single complete self-contained card
        st.markdown(
            f'<div class="card" style="padding:80px 20px;min-height:360px;'
            f'display:flex;flex-direction:column;justify-content:center;'
            f'align-items:center;text-align:center;">'
            f'<div style="font-size:4rem;margin-bottom:15px;">&#128172;</div>'
            f'<div style="font-size:1.2rem;color:{COLOR_SCHEME["title"]};'
            f'margin-bottom:10px;">Select a Conversation</div>'
            f'<div style="color:{COLOR_SCHEME["muted"]};">'
            f'Choose a contact from the inbox to start messaging'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

    spacer(24)

    # -------------------------------------------------------------------------
    # QUICK COMPOSE
    # -------------------------------------------------------------------------
    section_title("Quick Message", "&#9993;&#65039;")

    with st.form("quick_compose_form", clear_on_submit=True):
        fc1, fc2 = st.columns([2, 1], gap="medium")
        with fc1:
            recipient = st.selectbox(
                "To:",
                [
                    "Select recipient...",
                    "Maria Garcia",
                    "John Smith",
                    "Ahmed Hassan",
                    "Lisa Chen",
                    "Carlos Rodriguez",
                    "All Team",
                ],
            )
        with fc2:
            priority = st.selectbox("Priority", ["Normal", "Urgent", "Low"])

        message = st.text_area(
            "Message:",
            placeholder="Type your message here...",
            height=100,
        )

        col1, col2, col3 = st.columns([1, 1, 4])
        with col1:
            attached = st.checkbox("Attach file")
        with col2:
            submitted = st.form_submit_button("Send", use_container_width=True)

        if submitted:
            if recipient != "Select recipient..." and message.strip():
                tag = " [URGENT]" if priority == "Urgent" else ""
                st.success(f"Message{tag} sent to **{recipient}**!")
            else:
                st.warning("Please select a recipient and enter a message.")

    spacer(24)