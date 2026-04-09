"""
utils/session.py
Manages Streamlit session state for TalentScout.
"""

import streamlit as st

# Conversation stages in order
STAGES = [
    "greeting",
    "collect_name",
    "collect_email",
    "collect_phone",
    "collect_experience",
    "collect_position",
    "collect_location",
    "collect_techstack",
    "technical_questions",
    "farewell",
]

STAGE_LABELS = {
    "greeting":            "Welcome",
    "collect_name":        "Full Name",
    "collect_email":       "Email",
    "collect_phone":       "Phone",
    "collect_experience":  "Experience",
    "collect_position":    "Desired Role",
    "collect_location":    "Location",
    "collect_techstack":   "Tech Stack",
    "technical_questions": "Technical Assessment",
    "farewell":            "Complete",
}

STAGE_PROGRESS = {
    "greeting":            0,
    "collect_name":        10,
    "collect_email":       20,
    "collect_phone":       30,
    "collect_experience":  40,
    "collect_position":    50,
    "collect_location":    60,
    "collect_techstack":   70,
    "technical_questions": 85,
    "farewell":            100,
}

EXIT_KEYWORDS = {"exit", "quit", "bye", "goodbye", "stop", "end", "cancel"}


def init_session_state():
    """Initialize all session state variables if not already set."""
    defaults = {
        "messages": [],
        "stage": "greeting",
        "candidate": {
            "name": None,
            "email": None,
            "phone": None,
            "experience": None,
            "position": None,
            "location": None,
            "tech_stack": [],
        },
        "tech_questions": [],
        "current_tech_idx": 0,
        "questions_asked": 0,
        "conversation_ended": False,
        "initialized": False,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

    # Send the initial greeting once
    if not st.session_state.initialized:
        from utils.chat import get_bot_greeting
        greeting = get_bot_greeting()
        st.session_state.messages.append({"role": "assistant", "content": greeting})
        st.session_state.stage = "collect_name"
        st.session_state.initialized = True


def reset_session():
    """Clear all session state to start fresh."""
    for key in list(st.session_state.keys()):
        del st.session_state[key]


def advance_stage():
    """Move to the next stage in the pipeline."""
    idx = STAGES.index(st.session_state.stage)
    if idx + 1 < len(STAGES):
        st.session_state.stage = STAGES[idx + 1]


def is_exit_intent(text: str) -> bool:
    """Check if the user wants to exit."""
    return text.strip().lower() in EXIT_KEYWORDS


def get_progress() -> int:
    return STAGE_PROGRESS.get(st.session_state.stage, 0)
