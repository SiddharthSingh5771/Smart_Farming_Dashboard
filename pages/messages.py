# pages/messages.py
# Messages Page - Communication center

import streamlit as st

from components import (
    COLOR_SCHEME,
    spacer,
    page_title,
    section_title,
)

# Sample message threads (keyed by contact name)
_THREADS = {
    "Priya Sharma": [
        ("Priya Sharma", "Bhaiya, Field B ka irrigation schedule check kar lijiye?", "9:02 AM"),
        ("You",          "Haan, aaj dopahar mein dekh lunga.",                        "9:15 AM"),
        ("Priya Sharma", "Pump ka pressure bhi kam lag raha hai — irrigation update needed.", "9:48 AM"),
    ],
    "Vikram Singh": [
        ("Vikram Singh", "Sonalika tractor ki servicing ho gayi, pick up ke liye ready hai.",  "Yesterday"),
        ("You",          "Theek hai, kal subah bhijwa dena.",                                    "Yesterday"),
    ],
    "Arun Kumar": [
        ("Arun Kumar", "Sir, agle hafte ke liye chutti ka request bhej diya hai.",  "3h ago"),
        ("You",        "Theek hai, aaj approve kar dunga.",                           "2h ago"),
    ],
    "Meena Devi": [
        ("Meena Devi", "Latest crop analysis report attach kar diya hai review ke liye.", "Yesterday"),
    ],
    "Suresh Yadav": [
        ("Suresh Yadav", "Livestock health check ho gaya — sab janwar healthy hain.", "Yesterday"),
        ("You",          "Bahut accha, dhanyavaad update ke liye!",                     "Yesterday"),
    ],
}


def page_messages():
    """Messages page with selectable inbox contacts and conversation panel."""

    page_title("Messages", "Communication Center")
    spacer(10)

    contacts = [
        ("Priya Sharma",  "Irrigation update needed",    "2m ago",    True),
        ("Vikram Singh",  "Equipment ready for pickup",  "1h ago",    False),
        ("Arun Kumar",    "Leave request submitted",     "3h ago",    True),
        ("Meena Devi",    "Crop report attached",        "Yesterday", False),
        ("Suresh Yadav",  "Livestock health check done", "Yesterday", False),
    ]

    # -------------------------------------------------------------------------
    # INBOX + CHAT PANEL
    # -------------------------------------------------------------------------
    c1, c2 = st.columns([1, 2], gap="medium")

    with c1:
        # Radio buttons styled as contact rows
        contact_names = [c[0] for c in contacts]
        selected_idx  = st.radio(
            "Inbox",
            range(len(contacts)),
            format_func=lambda i: contacts[i][0],
            label_visibility="collapsed",
            key="inbox_selected",
        )

        # Render the contact list HTML (visual only — selection handled by radio above)
        inbox_rows = ""
        for i, (name, preview, time, unread) in enumerate(contacts):
            weight   = "700" if unread else "400"
            initials = "".join(p[0] for p in name.split()[:2])
            is_sel   = (i == selected_idx)
            bg       = "rgba(34,197,94,0.08)" if is_sel else "transparent"
            border   = f"border-left:3px solid {COLOR_SCHEME['green']};" if is_sel else "border-left:3px solid transparent;"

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
                f'padding:11px 8px;border-bottom:1px solid rgba(255,255,255,0.05);'
                f'background:{bg};{border}border-radius:0 8px 8px 0;">'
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

        st.markdown(
            f'<div class="card" style="padding:0 0 0 0;overflow:hidden;">'
            f'<div class="card-header" style="padding:12px 14px;">Inbox</div>'
            f'{inbox_rows}'
            f'</div>',
            unsafe_allow_html=True,
        )

    with c2:
        selected_name   = contact_names[selected_idx]
        thread          = _THREADS.get(selected_name, [])

        # Conversation header
        initials = "".join(p[0] for p in selected_name.split()[:2])
        st.markdown(
            f'<div class="card" style="padding:14px 18px;margin-bottom:8px;">'
            f'<div style="display:flex;align-items:center;gap:12px;">'
            f'<div style="width:40px;height:40px;border-radius:50%;'
            f'background:linear-gradient(135deg,#22c55e,#16a34a);'
            f'display:flex;align-items:center;justify-content:center;'
            f'font-weight:700;color:white;font-size:0.9rem;">{initials}</div>'
            f'<div style="font-weight:700;color:{COLOR_SCHEME["title"]};font-size:1rem;">{selected_name}</div>'
            f'</div>'
            f'</div>',
            unsafe_allow_html=True,
        )

        # Message bubbles
        bubbles_html = ""
        for sender, text, time_str in thread:
            is_self  = sender == "You"
            align    = "flex-end" if is_self else "flex-start"
            bg       = "rgba(34,197,94,0.2)" if is_self else "rgba(255,255,255,0.06)"
            color    = COLOR_SCHEME["title"]
            bubbles_html += (
                f'<div style="display:flex;justify-content:{align};margin-bottom:10px;">'
                f'<div style="max-width:75%;background:{bg};border-radius:14px;'
                f'padding:10px 14px;">'
                f'<div style="font-size:0.82rem;font-weight:600;'
                f'color:{COLOR_SCHEME["muted"]};margin-bottom:3px;">{sender}</div>'
                f'<div style="font-size:0.9rem;color:{color};line-height:1.5;">{text}</div>'
                f'<div style="font-size:0.72rem;color:{COLOR_SCHEME["muted"]};'
                f'margin-top:4px;text-align:right;">{time_str}</div>'
                f'</div>'
                f'</div>'
            )

        st.markdown(
            f'<div class="card" style="min-height:260px;padding:16px 18px;">'
            f'{bubbles_html}'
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
                    "Priya Sharma",
                    "Vikram Singh",
                    "Arun Kumar",
                    "Meena Devi",
                    "Suresh Yadav",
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
        with col2:
            submitted = st.form_submit_button("Send", use_container_width=True)

        if submitted:
            if recipient != "Select recipient..." and message.strip():
                tag = " [URGENT]" if priority == "Urgent" else ""
                st.success(f"Message{tag} sent to **{recipient}**!")
            else:
                st.warning("Please select a recipient and enter a message.")

    spacer(24)