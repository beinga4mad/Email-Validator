"""
Unit tests for email_validator.py
Tests format validation (RFC 5322, 1035, 1123 rules, not strictly), combined validation,
and DNS MX lookups.
"""

from email_validator import has_mx_record, is_valid_email, is_valid_format


def test_is_valid_format() -> None:
    # Valid formats
    assert is_valid_format("name@example.com") is True
    assert is_valid_format("  john_doe+cs50@sub.domain.org  ") is True
    assert is_valid_format("johndoe123@harvard.edu") is True

    # Invalid formats
    assert is_valid_format("") is False
    assert is_valid_format("simpleaddress") is False
    assert is_valid_format("user@domain") is False
    assert is_valid_format("user@domain.c") is False
    assert is_valid_format(".user@example.com") is False
    assert is_valid_format("user.@example.com") is False
    assert is_valid_format("user..name@example.com") is False
    assert is_valid_format("user@-example.com") is False


def test_is_valid_email() -> None:
    # Format check (check_mx defaults to False)
    assert is_valid_email("name@example.com") is True
    assert is_valid_email("invalid-email") is False


def test_has_mx_record() -> None:
    # Checks real DNS records (requires an internet connection)
    assert has_mx_record("gmail.com") is True
    assert has_mx_record("this-domain-does-not-exist-12345.com") is False