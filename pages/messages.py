# pages/messages.py
# Messages Page - Communication center

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title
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
    # MESSAGE INTERFACE
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([1, 2], gap="medium")

    with c1:
        st.markdown(
            f"""<div class="card"><div class="card-title">📥 Inbox</div>""",
            unsafe_allow_html=True
        )

        contacts = [
            ("Maria Garcia", "Irrigation update needed", "2m ago", True),
            ("John Smith", "Equipment ready", "1h ago", False),
            ("Ahmed Hassan", "Leave request", "3h ago", True),
            ("Lisa Chen", "Crop report attached", "Yesterday", False),
        ]

        for name, preview, time, unread in contacts:
            weight = "700" if unread else "400"
            dot = f'<span style="width:8px; height:8px; background:{COLOR_SCHEME["green"]}; border-radius:50%; display:inline-block;"></span>' if unread else ""

            st.markdown(
                f"""
                <div style="display:flex; justify-content:space-between; align-items:center;
                            padding:12px 0; border-bottom:1px solid rgba(255,255,255,0.05); cursor:pointer;">
                    <div style="display:flex; align-items:center; gap:10px;">
                        {dot}
                        <div>
                            <div style="font-weight:{weight}; color:{COLOR_SCHEME['title']};">{name}</div>
                            <div style="font-size:0.8rem; color:{COLOR_SCHEME['muted']}; 
                                        white-space:nowrap; overflow:hidden; text-overflow:ellipsis; max-width:150px;">
                                {preview}
                            </div>
                        </div>
                    </div>
                    <div style="font-size:0.75rem; color:{COLOR_SCHEME['muted']};">{time}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.markdown("</div>", unsafe_allow_html=True)

    with c2:
        st.markdown(
            f"""
            <div class="card" style="text-align:center; padding:80px 20px; min-height:400px; 
                                     display:flex; flex-direction:column; justify-content:center; align-items:center;">
                <div style="font-size:4rem; margin-bottom:15px;">💬</div>
                <div style="font-size:1.2rem; color:{COLOR_SCHEME['title']}; margin-bottom:10px;">
                    Select a Conversation
                </div>
                <div style="color:{COLOR_SCHEME['muted']};">
                    Choose a contact from the inbox to start messaging
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    spacer(24)

    # -------------------------------------------------------------------------
    # QUICK COMPOSE
    # -------------------------------------------------------------------------
    st.markdown(
        f"""<div class="card"><div class="card-title">✉️ Quick Message</div>""",
        unsafe_allow_html=True
    )

    recipient = st.selectbox(
        "To:",
        ["Select recipient...", "Maria Garcia", "John Smith", "Ahmed Hassan", "Lisa Chen", "All Team"]
    )

    message = st.text_area("Message:", placeholder="Type your message here...", height=100)

    col1, col2, col3 = st.columns([1, 1, 2])
    with col1:
        st.button("📎 Attach", use_container_width=True)
    with col2:
        if st.button("📤 Send", use_container_width=True):
            if recipient != "Select recipient..." and message:
                st.success(f"Message sent to {recipient}!")
            else:
                st.warning("Please select a recipient and enter a message.")

    st.markdown("</div>", unsafe_allow_html=True)