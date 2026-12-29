"""Tests for message_features."""

import pytest

from message_features import (
	caps_ratio,
	contains_url,
	count_digits,
	count_exclamations,
	extract_features,
)


@pytest.mark.parametrize(
	"message",
	["see https://example.com", "see HTTP://example.com", "see www.example.com"],
)
def test_contains_url_detects_common_url_forms(message):
	assert contains_url(message) is True


@pytest.mark.parametrize("message", ["see you at home", None, 123])
def test_contains_url_rejects_plain_and_non_string_input(message):
	assert contains_url(message) is False


def test_counts_and_caps_ratio():
	assert count_digits("call 0300-123") == 7
	assert count_digits(None) == 0
	assert count_exclamations("Win now!!!") == 3
	assert caps_ratio("AbC") == pytest.approx(2 / 3)
	assert caps_ratio("123 !!!") == 0.0
	assert caps_ratio(None) == 0.0


def test_extract_features_returns_all_signals():
	assert extract_features("Call 123!!") == {
		"length": 10,
		"digit_count": 3,
		"exclamation_count": 2,
		"caps_ratio": 0.25,
		"has_url": False,
	}
	assert extract_features(None)["length"] == 0
