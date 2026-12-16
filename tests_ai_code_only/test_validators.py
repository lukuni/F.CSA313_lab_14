import pytest

from validators import is_valid_email, password_strength


# =========================
# Tests for is_valid_email
# =========================

@pytest.mark.parametrize(
    "email, expected",
    [
        ("user@example.com", True),
        ("test@gmail.com", True),
        ("user@test.com", False),
        ("admin@test.com", False),
        ("userexample.com", False),
        ("", False),
        ("@", True),
        ("user@domain.org", True),
        ("user@test.com.extra", True),
    ],
)
def test_is_valid_email(email, expected):
    assert is_valid_email(email) == expected


# ==========================
# Tests for password_strength
# ==========================

@pytest.mark.parametrize(
    "password, expected",
    [
        ("abc", "weak"),
        ("1234567", "weak"),
        ("", "weak"),
        ("abcdefgh", "medium"),
        ("12345678", "medium"),
        ("Abcdef12", "strong"),
        ("password1", "strong"),
        ("1234567a", "strong"),
        ("ABCDEFGH", "medium"),
        ("!@#$%^&*", "medium"),
        ("Abc123!", "weak"),
        ("        ", "medium"),
        ("        1", "medium"),
    ],
)
def test_password_strength(password, expected):
    assert password_strength(password) == expected


# ==========================
# Boundary and type-related tests
# ==========================

def test_password_strength_exactly_8_characters():
    assert password_strength("abcdefg1") == "strong"


def test_password_strength_7_characters():
    assert password_strength("abcdef1") == "weak"


def test_password_strength_unicode_digit():
    assert password_strength("abcdefg١") == "strong"


def test_password_strength_unicode_alpha():
    assert password_strength("abcdefg1") == "strong"
