"""Hand-crafted signals that complement TF-IDF for SMS spam detection.

These features capture formatting tricks (links, phone numbers, shouting
in capitals, repeated punctuation) that word counts alone can miss.
"""

import re

_URL = re.compile(r"https?://|www\.", re.IGNORECASE)
_PHONE = re.compile(r"\+?\d[\d\s-]{7,}\d")


def message_features(text):
    """Return a dict of numeric features for one SMS message."""
    text = text or ""
    letters = [c for c in text if c.isalpha()]
    return {
        "length": len(text),
        "word_count": len(text.split()),
        "url_count": len(_URL.findall(text)),
        "phone_count": len(_PHONE.findall(text)),
        "digit_count": sum(c.isdigit() for c in text),
        "exclamation_count": text.count("!"),
        "currency_count": sum(text.count(s) for s in ("£", "$", "€")),
        "uppercase_ratio": (
            sum(c.isupper() for c in letters) / len(letters) if letters else 0.0
        ),
    }
