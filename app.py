"""
TalentScout Hiring Assistant
Main Streamlit application entry point.
"""

import streamlit as st
from utils.session import init_session_state, reset_session
from utils.chat import process_user_message
from utils.ui import render_header, render_sidebar, render_chat_bubble, render_input_area

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="TalentScout – Hiring Assistant",
    page_icon="🎯",
    layout="centered",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:ital,wght@0,300;0,400;0,500;1,300&display=swap');

/* ── Root variables ── */
:root {
    --bg:        #0a0f1e;
    --surface:   #111827;
    --surface2:  #1a2235;
    --accent:    #00e5b4;
    --accent2:   #7b61ff;
    --text:      #e8edf5;
    --muted:     #6b7a99;
    --border:    #1f2d47;
    --user-bg:   #1a2a4a;
    --bot-bg:    #111f35;
    --radius:    14px;
    --font-head: 'Syne', sans-serif;
    --font-body: 'DM Sans', sans-serif;
}

/* ── Global ── */
html, body, .stApp {
    background-color: var(--bg) !important;
    color: var(--text) !important;
    font-family: var(--font-body) !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1rem !important; max-width: 800px !important; }

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: var(--surface) !important;
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] * { color: var(--text) !important; }

/* ── Chat container ── */
.chat-container {
    display: flex;
    flex-direction: column;
    gap: 12px;
    padding: 8px 0 120px 0;
    max-height: 62vh;
    overflow-y: auto;
}

/* ── Messages ── */
.msg-row { display: flex; align-items: flex-start; gap: 10px; }
.msg-row.user { flex-direction: row-reverse; }

.avatar {
    width: 36px; height: 36px; border-radius: 50%;
    display: flex; align-items: center; justify-content: center;
    font-size: 16px; flex-shrink: 0;
}
.avatar.bot  { background: linear-gradient(135deg, var(--accent2), var(--accent)); }
.avatar.user { background: var(--user-bg); border: 1px solid var(--accent); }

.bubble {
    max-width: 78%;
    padding: 12px 16px;
    border-radius: var(--radius);
    font-size: 0.92rem;
    line-height: 1.6;
    font-family: var(--font-body);
}
.bubble.bot {
    background: var(--bot-bg);
    border: 1px solid var(--border);
    border-top-left-radius: 4px;
    color: var(--text);
}
.bubble.user {
    background: var(--user-bg);
    border: 1px solid rgba(0,229,180,0.25);
    border-top-right-radius: 4px;
    color: var(--text);
}

/* ── Typing indicator ── */
.typing { display: flex; gap: 5px; align-items: center; padding: 8px 0; }
.dot {
    width: 7px; height: 7px; border-radius: 50%;
    background: var(--accent);
    animation: bounce 1.2s infinite;
}
.dot:nth-child(2) { animation-delay: 0.2s; }
.dot:nth-child(3) { animation-delay: 0.4s; }
@keyframes bounce {
    0%,80%,100% { transform: scale(0.7); opacity:0.4; }
    40% { transform: scale(1); opacity:1; }
}

/* ── Progress bar ── */
.progress-wrap {
    background: var(--surface2);
    border-radius: 99px;
    height: 6px;
    overflow: hidden;
    margin: 4px 0 12px;
}
.progress-fill {
    height: 100%;
    border-radius: 99px;
    background: linear-gradient(90deg, var(--accent2), var(--accent));
    transition: width 0.4s ease;
}

/* ── Stage badge ── */
.stage-badge {
    display: inline-block;
    font-family: var(--font-head);
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent);
    background: rgba(0,229,180,0.08);
    border: 1px solid rgba(0,229,180,0.2);
    border-radius: 99px;
    padding: 3px 10px;
    margin-bottom: 8px;
}

/* ── Input area ── */
.stTextInput > div > div > input {
    background: var(--surface2) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    color: var(--text) !important;
    font-family: var(--font-body) !important;
    padding: 12px 16px !important;
}
.stTextInput > div > div > input:focus {
    border-color: var(--accent) !important;
    box-shadow: 0 0 0 2px rgba(0,229,180,0.15) !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, var(--accent2), var(--accent)) !important;
    color: #0a0f1e !important;
    font-family: var(--font-head) !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 10px 22px !important;
    transition: opacity 0.2s, transform 0.1s !important;
}
.stButton > button:hover { opacity: 0.85; transform: translateY(-1px); }

/* ── Info cards in sidebar ── */
.info-card {
    background: var(--surface2);
    border: 1px solid var(--border);
    border-radius: var(--radius);
    padding: 12px 14px;
    margin-bottom: 8px;
    font-size: 0.82rem;
}
.info-label {
    font-family: var(--font-head);
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: var(--muted);
    margin-bottom: 2px;
}
.info-value { color: var(--accent); font-weight: 500; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: var(--border); border-radius: 99px; }

/* ── Divider ── */
hr { border-color: var(--border) !important; }
</style>
""", unsafe_allow_html=True)


# ── Init session ──────────────────────────────────────────────────────────────
init_session_state()

# ── Sidebar ───────────────────────────────────────────────────────────────────
render_sidebar()

# ── Main area ─────────────────────────────────────────────────────────────────
render_header()

# Render chat history
st.markdown('<div class="chat-container" id="chat-box">', unsafe_allow_html=True)
for msg in st.session_state.messages:
    render_chat_bubble(msg["role"], msg["content"])
st.markdown('</div>', unsafe_allow_html=True)

# Input area (disabled after conversation ends)
if not st.session_state.conversation_ended:
    render_input_area()
else:
    st.markdown("""
    <div style="text-align:center;padding:24px 0;color:var(--muted);font-size:0.88rem;">
        ✅ This screening session has concluded. Thank you!
    </div>
    """, unsafe_allow_html=True)
    if st.button("🔄 Start New Session"):
        reset_session()
        st.rerun()
