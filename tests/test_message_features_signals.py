"""Currency, digit and www-link signals for message features."""

from message_features import extract_message_features


def test_currency_symbols_are_counted():
    features = extract_message_features("Win $100 or \u00a350 today")
    assert features["currency_count"] == 2


def test_digit_count_counts_each_digit():
    features = extract_message_features("Call 0300 1234567")
    assert features["digit_count"] == 11


def test_www_link_counts_as_url():
    features = extract_message_features("See www.example.com now")
    assert features["url_count"] == 1
