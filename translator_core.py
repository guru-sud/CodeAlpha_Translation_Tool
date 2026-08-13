"""
Core translation logic for the Language Translation Tool.
Wraps deep-translator's GoogleTranslator so the UI layer never
has to touch the underlying library directly.
"""

from deep_translator import GoogleTranslator


def get_supported_languages() -> dict:
    """
    Returns a dict of {language_name: language_code}, e.g. {"english": "en", ...}
    Pulled directly from deep-translator so it always matches what's supported.
    """
    return GoogleTranslator().get_supported_languages(as_dict=True)


def translate_text(text: str, source_lang: str = "auto", target_lang: str = "en") -> str:
    """
    Translates `text` from source_lang to target_lang.

    source_lang: language code, or "auto" to detect automatically
    target_lang: language code (e.g. "en", "fr", "hi")

    Returns the translated string. Raises ValueError on empty input.
    """
    if not text or not text.strip():
        raise ValueError("Input text is empty.")

    translated = GoogleTranslator(source=source_lang, target=target_lang).translate(text)
    return translated


if __name__ == "__main__":
    # Quick manual test
    sample = "Good morning! How are you today?"
    result = translate_text(sample, source_lang="auto", target_lang="hi")
    print(f"Original : {sample}")
    print(f"Translated: {result}")