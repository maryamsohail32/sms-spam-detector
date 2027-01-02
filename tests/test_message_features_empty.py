from message_features import message_features


def test_empty_message_has_zeroed_features():
    features = message_features("")
    assert features["length"] == 0
    assert features["word_count"] == 0
    assert features["uppercase_ratio"] == 0.0
    assert features["url_count"] == 0


def test_none_message_is_treated_as_empty():
    assert message_features(None) == message_features("")
