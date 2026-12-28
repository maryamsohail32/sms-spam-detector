import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from message_features import message_features


def test_whitespace_only_message_has_no_words():
    assert message_features("   ")["word_count"] == 0


def test_uppercase_ratio_is_bounded():
    assert 0.0 <= message_features("HELLO world") ["uppercase_ratio"] <= 1.0


def test_plain_message_has_no_url_or_phone_signal():
    features = message_features("See you at lunch tomorrow")
    assert features["url_count"] == 0
    assert features["phone_like_count"] == 0
