from message_features import message_features


def test_spammy_message_counts_url_currency_and_phone():
    features = message_features(
        "WINNER! Claim $500 at www.example.com or call +92 300 1234567"
    )
    assert features["url_count"] == 1
    assert features["currency_count"] == 1
    assert features["phone_count"] == 1
    assert features["exclamation_count"] == 1
    assert features["digit_count"] > 0


def test_plain_message_has_zero_spam_counts():
    features = message_features("See you at home after class")
    assert features["url_count"] == 0
    assert features["currency_count"] == 0
    assert features["phone_count"] == 0
    assert features["uppercase_ratio"] < 0.2
