from __future__ import annotations

from uvideo import config


def apply_text_transform(text: str) -> str:
    """Apply the configured text transform without changing the source file."""
    if config.TEXT_TRANSFORM == "none":
        return text
    if config.TEXT_TRANSFORM == "upper":
        return text.upper()
    if config.TEXT_TRANSFORM == "lower":
        return text.lower()
    if config.TEXT_TRANSFORM == "title":
        return text.title()
    if config.TEXT_TRANSFORM == "sentence":
        return to_sentence_case(text)

    return text


def to_sentence_case(text: str) -> str:
    """Capitalize the first letter after sentence boundaries and newlines."""
    result = []
    capitalize_next = True

    for char in text:
        if capitalize_next and char.isalpha():
            result.append(char.upper())
            capitalize_next = False
        else:
            result.append(char)

        if char in ".?!\n":
            capitalize_next = True
        elif not char.isspace():
            capitalize_next = False

    return "".join(result)
