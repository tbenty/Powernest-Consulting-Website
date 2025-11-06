import re
from django import template

register = template.Library()

SMALL_WORDS = {
    "and", "or", "the", "of", "in", "on", "at", "for", "to", "a", "an", "by", "with", "from", "as",
    "but"
}


@register.filter(name="smart_title")
def smart_title(value):
    """
    Title-case strings that are ALL CAPS while preserving small words in lower-case.
    - Leaves strings that aren't all-caps unchanged (so properly cased alt text stays as-is)
    - Leaves strings starting with an em dash (—) unchanged (e.g., "— Student")
    - Handles commas and whitespace separators gracefully.
    """
    if not isinstance(value, str):
        return value

    s = value.strip()
    # Keep em-dash lead-ins (quotes like "— Student")
    if s.startswith("—"):
        return value

    # Only transform if the text is ALL CAPS (rough heuristic)
    # Ignore non-alpha when checking case by filtering to letters
    letters_only = ''.join(ch for ch in s if ch.isalpha())
    if not letters_only:
        return value
    if letters_only.upper() != letters_only:
        return value

    # Lowercase the whole string, then rebuild with small-word rules
    s_lower = s.lower()
    parts = re.split(r"(\s+|,)", s_lower)

    out = []
    first_word = True
    for part in parts:
        # Keep separators
        if re.fullmatch(r"\s+|,", part):
            out.append(part)
            continue
        word = part
        if not word:
            out.append(word)
            continue
        if first_word:
            out.append(word.capitalize())
            first_word = False
            continue
        if word in SMALL_WORDS:
            out.append(word)
        else:
            # Capitalize first letter; keep rest lower
            out.append(word[0:1].upper() + word[1:])

    # Preserve original leading/trailing whitespace
    rebuilt = ''.join(out)
    prefix = value[:len(value) - len(value.lstrip())]
    suffix = value[len(value.rstrip()):]
    return f"{prefix}{rebuilt}{suffix}"


# Note: webp_path filter removed as part of reverting image optimization
