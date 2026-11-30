"""Tests for data_utils."""

import pytest

from data_utils import validate_json, clean_text


def test_validate_json_valid():
    assert validate_json({"key": "value"}) is True


def test_validate_json_invalid():
    assert validate_json("not a dict") is False
    assert validate_json([]) is False


def test_clean_text():
    assert clean_text("  hello   world  ") == "hello world"
    assert clean_text("no extra spaces") == "no extra spaces"
