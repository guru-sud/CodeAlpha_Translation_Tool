"""
Streamlit UI for the CodeAlpha Language Translation Tool.
Run with: python -m streamlit run app.py
"""

import streamlit as st
from translator_core import get_supported_languages, translate_text

st.set_page_config(page_title="Language Translator", page_icon="🌐", layout="centered")

st.title("🌐 Language Translation Tool")
st.caption("Built with Streamlit + Google Translate (via deep-translator) — CodeAlpha AI Internship")


@st.cache_data
def load_languages():
    return get_supported_languages()  # {"english": "en", "hindi": "hi", ...}


languages = load_languages()
language_names = sorted(languages.keys())

# Keep source/target selection in session_state so the swap button can modify them
if "source_choice" not in st.session_state:
    st.session_state.source_choice = "Auto Detect"
if "target_choice" not in st.session_state:
    st.session_state.target_choice = "english" if "english" in language_names else language_names[0]


def swap_languages():
    """
    Callback for the swap button. Streamlit runs callbacks to completion
    BEFORE the script reruns and widgets are recreated, so it's safe to
    mutate session_state here directly — this avoids the ordering bugs
    that come from calling st.rerun() manually inside the script body.
    """
    if st.session_state.source_choice != "Auto Detect":
        st.session_state.source_choice, st.session_state.target_choice = (
            st.session_state.target_choice,
            st.session_state.source_choice,
        )
    else:
        st.session_state._swap_blocked = True


col1, col_swap, col2 = st.columns([5, 1, 5])

with col1:
    source_choice = st.selectbox(
        "From",
        ["Auto Detect"] + language_names,
        key="source_choice",
    )

with col_swap:
    st.markdown("<br>", unsafe_allow_html=True)  # vertical spacer to align button with dropdowns
    st.button("⇄", help="Swap languages", on_click=swap_languages)

if st.session_state.get("_swap_blocked", False):
    st.toast("Pick a specific source language before swapping.")
    st.session_state._swap_blocked = False

with col2:
    target_choice = st.selectbox(
        "To",
        language_names,
        key="target_choice",
    )

input_text = st.text_area("Enter text to translate", height=150, placeholder="Type something...")
st.caption(f"{len(input_text)} characters")

if st.button("Translate", type="primary"):
    if not input_text.strip():
        st.warning("Please enter some text first.")
    else:
        source_code = "auto" if source_choice == "Auto Detect" else languages[source_choice]
        target_code = languages[target_choice]

        try:
            with st.spinner("Translating..."):
                result = translate_text(input_text, source_lang=source_code, target_lang=target_code)
            st.success("Translation complete")
            st.text_area("Translated text", value=result, height=150)
            st.caption(f"{len(result)} characters")
        except Exception as e:
            st.error(f"Something went wrong: {e}")

st.divider()
st.caption("Tip: use 'Auto Detect' if you're not sure what language the input is in.")