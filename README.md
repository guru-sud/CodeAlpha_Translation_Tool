# CodeAlpha Language Translation Tool 🌐

A web-based language translation app built during my **CodeAlpha AI Internship**. Translates text between 100+ languages using Google Translate, with an auto-detect source option and a simple, clean UI.

## 🚀 Live Demo
[Add your deployed Streamlit link here once deployed]

## Features
- Translate between 100+ languages
- Auto-detect source language
- One-click swap between source/target languages
- Character counters for input and output
- Clean, responsive Streamlit UI

## Tech Stack
- **Python 3.14**
- **Streamlit** — web UI framework
- **deep-translator** — Google Translate wrapper (no API key required)

## How It Works
The app has two parts:
- `translator_core.py` — core translation logic, wraps `deep-translator`'s `GoogleTranslator` and exposes simple functions (`translate_text`, `get_supported_languages`)
- `app.py` — Streamlit UI that calls the core module and renders the interface

## Run Locally

```bash
git clone https://github.com/guru-sud/CodeAlpha_Translation_Tool.git
cd CodeAlpha_Translation_Tool
pip install -r requirements.txt
python -m streamlit run app.py
```

Then open `http://localhost:8501` in your browser.

## Project Structure
```
CodeAlpha_Translation_Tool/
├── app.py                 # Streamlit UI
├── translator_core.py     # Core translation logic
├── requirements.txt       # Dependencies
└── README.md
```

## About
This project was built as part of the **CodeAlpha AI Internship** (Task 1: Language Translation Tool).

---
Connect with me on [LinkedIn](#) | Check out my other CodeAlpha projects on [GitHub](https://github.com/guru-sud)