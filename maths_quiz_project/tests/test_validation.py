"""
Unit tests for validation functions.
"""

from validation import validate_number


def test_valid_number():
    assert validate_number("10") == True


def test_invalid_number():
    assert validate_number("abc") == False


def test_negative_number():
    assert validate_number("-5") == True