"""Tests for message_features.message_features."""

import pytest

from message_features import message_features


def test_spam_like_message_features():
	features = message_features(
		"WIN now!!! visit www.example.com call 03001234567"
	)
	assert features["length"] == 49
	assert features["word_count"] == 6
	assert features["url_count"] == 1
	assert features["phone_count"] == 1
	assert features["digit_count"] == 11
	assert features["exclamation_count"] == 3
	assert features["uppercase_ratio"] == pytest.approx(3 / 28)


def test_empty_and_none_messages_have_zero_features():
	for value in ("", None):
		features = message_features(value)
		assert features["length"] == 0
		assert features["word_count"] == 0
		assert features["url_count"] == 0
		assert features["phone_count"] == 0
		assert features["uppercase_ratio"] == 0.0


def test_plain_message_has_no_url_or_phone_signal():
	features = message_features("See you at home")
	assert features["url_count"] == 0
	assert features["phone_count"] == 0
	assert features["digit_count"] == 0
