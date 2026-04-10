# pages/messages.py
# Messages Page - Communication center

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
)


def page_messages():
    """
    Messages page.
    Communication center for team messaging.
    """
    # -------------------------------------------------------------------------
    # PAGE HEADER
    # -------------------------------------------------------------------------
    page_title("Messages", "Communication Center")
    spacer(10)

    # -------------------------------------------------------------------------
    # STATS ROW
    # -------------------------------------------------------------------------
    s1, s2, s3, s4 = st.columns(4, gap="medium")

    stats = [
        (s1, "📥", "12", "Total Messages"),
        (s2, "🔴", "2", "Unread"),
        (s3, "✅", "10", "Read"),
        (s4, "👥", "5", "Contacts"),
    ]
    for col, icon, val, label in stats:
        with col:
            st.markdown(
                f"""
                <div class="card" style="text-align:center; padding:16px 10px;">
                    <div style="font-size:1.4rem;">{icon}</div>
                    <div style="font-size:1.5rem; font-weight:800; color:{COLOR_SCHEME['title']}; margin:4px 0;">{val}</div>
                    <div style="font-size:0.78rem; color:{COLOR_SCHEME['muted']};">{label}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    spacer(20)

    # -------------------------------------------------------------------------
    # INBOX + CONVERSATION VIEW
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([1, 2], gap="medium")

    contacts = [
        ("Maria Garcia",   "MG", "Irrigation update needed", "2m ago",   True,  "#22c55e"),
        ("John Smith",     "JS", "Equipment ready for use",  "1h ago",   False, "#3b82f6"),
        ("Ahmed Hassan",   "AH", "Leave request submitted",  "3h ago",   True,  "#f59e0b"),
        ("Lisa Chen",      "LC", "Crop report attached",     "Yesterday", False, "#8b5cf6"),
        ("Carlos Rodriguez","CR","Feed stock running low",   "2 days ago",False, "#ef4444"),
    ]

    with c1:
        st.markdown(
            f"""
            <div class="card">
                <div class="card-title">📥 Inbox
                    <span class="badge b-red" style="margin-left:8px; font-size:0.65rem;">2 New</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        if "active_contact" not in st.session_state:
            st.session_state["active_contact"] = None

        for name, initials, preview, time_ago, unread, color in contacts:
            is_active = st.session_state["active_contact"] == name
            active_class = "active" if is_active else ""
            weight = "700" if unread else "400"
            dot_html = '<div class="avatar-unread-dot"></div>' if unread else '<div style="width:8px;"></div>'

            st.markdown(
                f"""
                <div class="inbox-item {active_class}">
                    {dot_html}
                    <div class="avatar-circle" style="background:{color};">
                        {initials}
                    </div>
                    <div style="flex:1;min-width:0;">
                        <div style="font-weight:{weight};color:{COLOR_SCHEME['title']};font-size:0.88rem;">{name}</div>
                        <div style="font-size:0.75rem;color:{COLOR_SCHEME['muted']};
                                    white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                            {preview}
                        </div>
                    </div>
                    <div style="font-size:0.7rem;color:{COLOR_SCHEME['muted']};flex-shrink:0;">{time_ago}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if st.button(f"Open", key=f"contact_{name}", use_container_width=True,
                         help=f"Open conversation with {name}"):
                st.session_state["active_contact"] = name
                st.rerun()

    with c2:
        active = st.session_state.get("active_contact")

        if active:
            contact_data = {c[0]: c for c in contacts}
            _, initials, _, _, _, color = contact_data[active]

            # Chat header
            st.markdown(
                f"""
                <div class="card chat-header">
                    <div class="avatar-circle" style="width:44px;height:44px;background:{color};font-size:0.9rem;">
                        {initials}
                    </div>
                    <div>
                        <div style="font-weight:700;color:{COLOR_SCHEME['title']};font-size:1rem;">{active}</div>
                        <div style="font-size:0.75rem;color:{COLOR_SCHEME['green']};">● Online</div>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Sample conversation thread
            messages_thread = {
                "Maria Garcia": [
                    ("them", "Hi! The irrigation system in Field 2 is running low on water pressure.", "9:10 AM"),
                    ("me",   "Thanks for the heads up. I'll check the pump immediately.",             "9:12 AM"),
                    ("them", "Also, the forecast shows heavy rain tomorrow. Should we reduce watering?", "9:15 AM"),
                    ("me",   "Yes, let's reduce by 40% today. Good thinking.",                        "9:17 AM"),
                    ("them", "Irrigation update needed for Field 3 as well.",                          "9:20 AM"),
                ],
                "John Smith": [
                    ("them", "The John Deere tractor is serviced and ready for use.", "8:30 AM"),
                    ("me",   "Great! Please send it to Field 5 for ploughing.",       "8:35 AM"),
                    ("them", "Equipment ready. Heading to Field 5 now.",               "8:40 AM"),
                ],
                "Ahmed Hassan": [
                    ("them", "I'd like to request leave from 15th to 18th April.",    "Yesterday"),
                    ("me",   "I'll review and get back to you by tomorrow.",           "Yesterday"),
                    ("them", "Thank you. Please let me know when approved.",            "Yesterday"),
                ],
                "Lisa Chen": [
                    ("them", "The crop yield report for Q1 is ready. Please review.", "2 days ago"),
                    ("me",   "Thanks Lisa! I'll go through it this afternoon.",        "2 days ago"),
                ],
                "Carlos Rodriguez": [
                    ("them", "Feed stock for cattle is running low — about 2 days left.", "2 days ago"),
                    ("me",   "Order placed. Delivery expected by Friday.",                "2 days ago"),
                    ("them", "Perfect, thank you!",                                       "2 days ago"),
                ],
            }

            thread = messages_thread.get(active, [])
            chat_html = ""
            for sender, text, ts in thread:
                if sender == "me":
                    chat_html += f"""
                    <div style="display:flex;justify-content:flex-end;">
                        <div class="message-bubble message-me">
                            <div class="message-text" style="color:#f0fdf4;">{text}</div>
                            <div class="message-time" style="color:rgba(240,253,244,0.6);text-align:right;">{ts}</div>
                        </div>
                    </div>"""
                else:
                    chat_html += f"""
                    <div style="display:flex;justify-content:flex-start;">
                        <div class="message-bubble message-them">
                            <div class="message-text">{text}</div>
                            <div class="message-time">{ts}</div>
                        </div>
                    </div>"""

            st.markdown(
                f"""
                <div class="card chat-container">
                    {chat_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Reply box
            reply = st.text_input("", placeholder=f"Message {active}...", key="reply_input",
                                  label_visibility="collapsed")
            btn_col1, btn_col2, btn_col3 = st.columns([1, 1, 3])
            with btn_col1:
                st.button("📎", key="attach_btn", help="Attach file", use_container_width=True)
            with btn_col2:
                if st.button("📤 Send", key="send_reply", use_container_width=True):
                    if reply:
                        st.success(f"Message sent to {active}!")
                    else:
                        st.warning("Please type a message first.")
        else:
            st.markdown(
                f"""
                <div class="card" style="min-height:400px; display:flex; flex-direction:column;
                            justify-content:center; align-items:center; text-align:center; padding:80px 20px;">
                    <div style="font-size:4rem; margin-bottom:15px;">💬</div>
                    <div style="font-size:1.2rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                        Select a Conversation
                    </div>
                    <div style="color:{COLOR_SCHEME['muted']};">
                        Choose a contact from the inbox to start messaging
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    spacer(24)

    # -------------------------------------------------------------------------
    # QUICK COMPOSE
    # -------------------------------------------------------------------------
    st.markdown(
        f"""<div class="card"><div class="card-title">✉️ Quick Compose</div></div>""",
        unsafe_allow_html=True,
    )

    qc1, qc2 = st.columns([1, 2], gap="medium")
    with qc1:
        recipient = st.selectbox(
            "To:",
            ["Select recipient...", "Maria Garcia", "John Smith",
             "Ahmed Hassan", "Lisa Chen", "Carlos Rodriguez", "All Team"],
            label_visibility="visible",
        )
        subject = st.text_input("Subject:", placeholder="Enter subject...")

    with qc2:
        message_body = st.text_area("Message:", placeholder="Type your message here...", height=120)
        col_a, col_b, col_c = st.columns([1, 1, 2])
        with col_a:
            st.button("📎 Attach File", use_container_width=True, key="compose_attach")
        with col_b:
            if st.button("📤 Send Message", use_container_width=True, key="compose_send"):
                if recipient != "Select recipient..." and message_body:
                    st.success(f"✅ Message sent to {recipient}!")
                else:
                    st.warning("Please select a recipient and enter a message.")
