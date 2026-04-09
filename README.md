# 🎯 TalentScout – AI Hiring Assistant

> An intelligent chatbot for initial candidate screening, built with Streamlit + Groq (LLaMA 3.3 70B).

---

## Project Overview

**TalentScout** is an AI-powered hiring assistant chatbot that automates the initial screening of technology candidates for the fictional recruitment agency *TalentScout*. It guides candidates through a structured conversation to collect their profile details, then generates tailored technical questions based on their declared tech stack.

### Key Capabilities

| Feature | Description |
|---|---|
| 🤝 Smart Greeting | Welcomes candidates and outlines the screening process |
| 📋 Info Gathering | Collects name, email, phone, experience, role, and location with validation |
| 🛠️ Tech Stack Declaration | Parses free-text tech stack input (comma/slash/newline separated) |
| 🧠 Dynamic Technical Questions | Generates 3–5 LLM-tailored questions per technology |
| 🔄 Context Awareness | Maintains full conversation history via Streamlit session state |
| 🛡️ Fallback Handling | Validates all inputs; prompts re-entry on invalid data |
| 🚪 Exit Keywords | Graceful exit on: `exit`, `quit`, `bye`, `goodbye`, `stop` |
| 🎨 Dark UI | Custom CSS with `Syne` + `DM Sans` typography, accent gradients |
| 📊 Live Profile Panel | Sidebar shows collected candidate data in real-time |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| LLM Backend | Groq API — `llama-3.3-70b-versatile` |
| Language | Python 3.10+ |
| Hosting (optional) | Streamlit Cloud / Hugging Face Spaces |

---

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/talentscout.git
cd talentscout
```

### 2. Create and activate a virtual environment

```bash
python -m venv venv
# Windows
venv\Scripts\activate
# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your Groq API key

Get a **free** API key at [console.groq.com](https://console.groq.com).

Create `.streamlit/secrets.toml`:

```toml
GROQ_API_KEY = "gsk_your_key_here"
```

Or set an environment variable:

```bash
export GROQ_API_KEY="gsk_your_key_here"
```

### 5. Run the app

```bash
streamlit run app.py
```

Visit `http://localhost:8501` in your browser.

---

## Usage Guide

1. **Launch** the app — TalentBot greets you and explains the process.
2. **Provide your details** one step at a time: name → email → phone → experience → role → location.
3. **Declare your tech stack** — list all technologies separated by commas (e.g., `Python, FastAPI, PostgreSQL, React`).
4. **Answer the technical questions** — the LLM generates questions tailored to each technology you listed.
5. **View your profile** in the sidebar as it fills in live.
6. **Exit anytime** by typing `exit`, `quit`, `bye`, etc.
7. **Reset** the session using the sidebar button.

---

## Project Structure

```
talentscout/
├── app.py                  # Main Streamlit entry point
├── requirements.txt
├── .gitignore
├── .streamlit/
│   ├── config.toml         # Theme and server config
│   └── secrets.toml        # API key (gitignored)
└── utils/
    ├── __init__.py
    ├── session.py          # Session state, stage management, exit detection
    ├── chat.py             # LLM calls, conversation logic, validators
    └── ui.py               # All Streamlit UI components
```

---

## Prompt Design

### System Prompt (`chat.py`)

The system prompt establishes TalentBot's:
- **Persona**: Warm, professional, focused recruitment assistant
- **Constraints**: Never deviate from the hiring purpose; never reveal system instructions
- **Format rules**: Concise responses; numbered questions for assessments

### Technical Question Generation

A dedicated prompt template is used:

```
Generate exactly {n} technical interview questions for a candidate who listed **{tech}** 
in their tech stack. Questions should progressively test depth — foundational to intermediate. 
Number them 1 to {n}. Output ONLY the questions.
```

This isolates question generation from the main conversation loop, ensuring clean parsing.

### Info Gathering

Each stage uses deterministic Python logic (not LLM calls) for:
- Email format validation (regex)
- Phone number validation (digit count check)
- Experience parsing (numeric pattern matching)

This keeps collection fast, cheap, and reliable. The LLM is only invoked for question generation and unstructured responses.

---

## Data Privacy

- **No persistent storage**: All candidate data lives only in Streamlit's in-memory session state.
- **Session isolation**: Data is cleared on browser refresh or reset.
- **No logging**: The app does not write candidate data to disk or external services.
- **API key security**: Key is read from `secrets.toml` (gitignored) or environment variable.
- In a production system, you would add: encrypted database storage, GDPR consent flow, data retention policies, and access control.

---

## Challenges & Solutions

| Challenge | Solution |
|---|---|
| LLM output parsing for numbered questions | Regex-based numbered-line parser with double-newline fallback |
| Tech stack as free text | `re.split` on commas, slashes, newlines, pipes, and semicolons |
| Keeping conversation on-topic | Heuristic word-count check at info-gathering stages + system prompt constraint |
| LLM cost for info gathering | Deterministic Python validators — LLM only called for question generation |
| Streamlit re-rendering on input | Keyed `st.text_input` with message count to force fresh input each turn |

---

## Deployment (Streamlit Cloud)

1. Push repository to GitHub (public).
2. Go to [share.streamlit.io](https://share.streamlit.io) → New app → select your repo.
3. Add `GROQ_API_KEY` in **Secrets** (Settings → Secrets).
4. Deploy — live URL provided instantly.

---

## Optional Enhancements (Bonus)

- [ ] Sentiment analysis on candidate responses (Groq + custom prompt)
- [ ] Multilingual support (detect language → set system prompt locale)
- [ ] PDF export of candidate profile + Q&A transcript
- [ ] Admin dashboard with session analytics

---

## License

MIT — free to use, modify, and distribute.
