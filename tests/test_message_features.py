from message_features import message_features


def test_spammy_message_features():
    features = message_features("WINNER!! Claim at https://example.com or call +92 300 1234567")
    assert features["url_count"] == 1
    assert features["phone_count"] >= 1
    assert features["exclamation_count"] == 2
    assert features["uppercase_ratio"] > 0


def test_plain_message_has_no_spam_signals():
    features = message_features("see you at home")
    assert features["url_count"] == 0
    assert features["phone_count"] == 0
    assert features["uppercase_ratio"] == 0.0


def test_empty_message_is_safe():
    features = message_features("")
    assert features["length"] == 0
    assert features["word_count"] == 0
    assert features["uppercase_ratio"] == 0.0

def test_currency_digit_and_www_features():
    features = message_features("Pay $50 or Rs 500 at www.example.com, code 123")
    assert features["currency_count"] == 2
    assert features["digit_count"] == 8
    assert features["url_count"] == 1
    assert features["word_count"] == 9
