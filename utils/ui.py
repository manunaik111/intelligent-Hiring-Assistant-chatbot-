"""
utils/ui.py
Streamlit UI components for TalentScout Hiring Assistant.
"""

import streamlit as st
from utils.session import (
    STAGE_LABELS, get_progress, reset_session
)
from utils.chat import process_user_message


def render_header():
    """Render the top header bar."""
    st.markdown("""
    <div style="display:flex;align-items:center;gap:14px;margin-bottom:16px;">
        <div style="
            width:44px;height:44px;border-radius:12px;
            background:linear-gradient(135deg,#7b61ff,#00e5b4);
            display:flex;align-items:center;justify-content:center;
            font-size:22px;flex-shrink:0;">
            🎯
        </div>
        <div>
            <div style="font-family:'Syne',sans-serif;font-size:1.2rem;font-weight:800;
                        color:#e8edf5;letter-spacing:-0.01em;">TalentScout</div>
            <div style="font-size:0.78rem;color:#6b7a99;">AI Hiring Assistant · Initial Screening</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # Progress bar
    progress = get_progress()
    stage_label = STAGE_LABELS.get(st.session_state.stage, "")
    st.markdown(f"""
    <div style="margin-bottom:6px;display:flex;align-items:center;justify-content:space-between;">
        <span class="stage-badge">{stage_label}</span>
        <span style="font-size:0.72rem;color:#6b7a99;">{progress}% complete</span>
    </div>
    <div class="progress-wrap">
        <div class="progress-fill" style="width:{progress}%;"></div>
    </div>
    """, unsafe_allow_html=True)


def render_sidebar():
    """Render candidate info panel in sidebar."""
    with st.sidebar:
        st.markdown("""
        <div style="font-family:'Syne',sans-serif;font-size:1rem;font-weight:800;
                    color:#e8edf5;margin-bottom:4px;">Candidate Profile</div>
        <div style="font-size:0.75rem;color:#6b7a99;margin-bottom:14px;">
            Collected so far
        </div>
        """, unsafe_allow_html=True)

        c = st.session_state.candidate
        fields = [
            ("Name",       c.get("name")),
            ("Email",      c.get("email")),
            ("Phone",      c.get("phone")),
            ("Experience", f"{c.get('experience')} yr(s)" if c.get("experience") else None),
            ("Position",   c.get("position")),
            ("Location",   c.get("location")),
        ]
        for label, val in fields:
            if val:
                st.markdown(f"""
                <div class="info-card">
                    <div class="info-label">{label}</div>
                    <div class="info-value">{val}</div>
                </div>
                """, unsafe_allow_html=True)

        # Tech stack tags
        if c.get("tech_stack"):
            st.markdown("""
            <div class="info-card">
                <div class="info-label">Tech Stack</div>
            """, unsafe_allow_html=True)
            tags_html = " ".join(
                f'<span style="display:inline-block;background:rgba(0,229,180,0.1);'
                f'border:1px solid rgba(0,229,180,0.25);border-radius:6px;'
                f'padding:2px 8px;font-size:0.75rem;color:#00e5b4;margin:2px;">{t}</span>'
                for t in c["tech_stack"]
            )
            st.markdown(f'<div style="margin-top:4px;">{tags_html}</div></div>',
                        unsafe_allow_html=True)

        st.divider()

        # Q&A progress
        if st.session_state.tech_questions:
            asked = st.session_state.questions_asked
            total = len(st.session_state.tech_questions)
            st.markdown(f"""
            <div style="font-size:0.78rem;color:#6b7a99;margin-bottom:6px;">Technical Questions</div>
            <div style="font-size:1.4rem;font-family:'Syne',sans-serif;font-weight:800;
                        color:#00e5b4;">{asked}<span style="font-size:0.9rem;color:#6b7a99;">/{total}</span></div>
            <div style="font-size:0.72rem;color:#6b7a99;">answered</div>
            """, unsafe_allow_html=True)
            st.divider()

        # Reset button
        if st.button("↩ Reset Session", use_container_width=True):
            reset_session()
            st.rerun()

        st.markdown("""
        <div style="font-size:0.68rem;color:#3a4a66;margin-top:auto;padding-top:20px;text-align:center;">
            TalentScout © 2025 · Data handled per GDPR
        </div>
        """, unsafe_allow_html=True)


def render_chat_bubble(role: str, content: str):
    """Render a single chat message bubble."""
    if role == "assistant":
        avatar_html = '<div class="avatar bot">🤖</div>'
        bubble_class = "bot"
    else:
        avatar_html = '<div class="avatar user">👤</div>'
        bubble_class = "user"

    # Convert markdown bold to HTML for display
    import re
    html_content = content.replace("\n", "<br>")
    html_content = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", html_content)
    html_content = re.sub(r"_(.+?)_", r"<em>\1</em>", html_content)
    html_content = html_content.replace("---", "<hr style='border-color:#1f2d47;margin:8px 0;'>")

    row_class = "user" if role == "user" else "bot"
    st.markdown(f"""
    <div class="msg-row {row_class}">
        {avatar_html}
        <div class="bubble {bubble_class}">{html_content}</div>
    </div>
    """, unsafe_allow_html=True)


def render_input_area():
    """Render the chat input form."""
    col1, col2 = st.columns([5, 1])
    with col1:
        user_input = st.text_input(
            label="Your response",
            placeholder="Type your response here…",
            label_visibility="collapsed",
            key=f"input_{len(st.session_state.messages)}",
        )
    with col2:
        send = st.button("Send →", use_container_width=True)

    if send and user_input.strip():
        _handle_send(user_input.strip())


def _handle_send(text: str):
    """Add user message, get bot reply, update state."""
    # Add user message
    st.session_state.messages.append({"role": "user", "content": text})

    # Get bot reply
    with st.spinner(""):
        reply = process_user_message(text)

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.rerun()
