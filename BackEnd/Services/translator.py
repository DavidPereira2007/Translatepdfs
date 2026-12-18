"""Tradução local por trechos para português do Brasil usando Argos."""

import re

import argostranslate.translate


MAX_CHUNK_CHARACTERS = 1_000
SENTENCE_BOUNDARY = re.compile(r"(?<=[.!?])\s+")


def split_text_into_chunks(text: str, max_characters: int = MAX_CHUNK_CHARACTERS) -> list[str]:
    """Agrupa frases em trechos limitados, evitando cortar palavras."""
    sentences = SENTENCE_BOUNDARY.split(" ".join(text.split()))
    chunks: list[str] = []
    current = ""

    for sentence in sentences:
        while len(sentence) > max_characters:
            split_at = sentence.rfind(" ", 0, max_characters + 1)
            if split_at <= 0:
                split_at = max_characters
            part, sentence = sentence[:split_at].strip(), sentence[split_at:].strip()
            if current:
                chunks.append(current)
                current = ""
            chunks.append(part)

        candidate = f"{current} {sentence}".strip()
        if current and len(candidate) > max_characters:
            chunks.append(current)
            current = sentence
        else:
            current = candidate

    if current:
        chunks.append(current)
    return chunks


def translate_english_to_portuguese(text: str) -> str:
    """Traduz texto com o modelo local inglês → português brasileiro."""
    normalized_text = " ".join(text.split())
    if not normalized_text:
        raise ValueError("O texto para tradução não pode estar vazio.")

    try:
        source = argostranslate.translate.get_language_from_code("en")
        target = argostranslate.translate.get_language_from_code("pb")
        translation = source.get_translation(target) if source and target else None
    except Exception as error:
        raise RuntimeError(
            "Não foi possível carregar o Argos Translate. Instale as dependências "
            "e o modelo pt-BR com `py BackEnd/setup_model.py`."
        ) from error

    if translation is None:
        raise RuntimeError(
            "Modelo inglês → português brasileiro não instalado. Execute `py BackEnd/setup_model.py`."
        )

    return " ".join(translation.translate(chunk) for chunk in split_text_into_chunks(normalized_text))
