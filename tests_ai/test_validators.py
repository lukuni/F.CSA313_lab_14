import pytest

from validators import is_valid_email, password_strength


# =========================
# Tests for is_valid_email
# =========================

@pytest.mark.parametrize(
    "email",
    [
        "user@example.com",
        "a@b.com",
        "test@gmail.com",
        "user@domain.org",
        "first.last@example.co.uk",
    ],
)
def test_valid_email(email):
    assert is_valid_email(email) is True


@pytest.mark.parametrize(
    "email",
    [
        "userexample.com",  # @ байхгүй
        "a@@b.com",         # @ яг нэг байх ёстой
        "@b.com",           # @-ийн өмнө хоосон биш байх ёстой
        "a@bcom",            # @-ийн дараа цэг байх ёстой
        "x@test.com",        # test.com домэйныг хориглоно
        "user@test.com",
        "",
    ],
)
def test_invalid_email(email):
    assert is_valid_email(email) is False


# ==========================
# Tests for password_strength
# ==========================

@pytest.mark.parametrize(
    "password",
    [
        "",
        "a",
        "abc123",
        "1234567",
        "abcdefg",
    ],
)
def test_password_strength_weak(password):
    assert password_strength(password) == "weak"


@pytest.mark.parametrize(
    "password",
    [
        "abcdefgh",   # Зөвхөн үсэг
        "12345678",   # Зөвхөн тоо
        "ABCDEFGH",   # Том үсэг
        "!@#$%^&*",   # Тусгай тэмдэгт
    ],
)
def test_password_strength_medium(password):
    assert password_strength(password) == "medium"


@pytest.mark.parametrize(
    "password",
    [
        "abc12345",
        "Password1",
        "1234567a",
        "Test@2026",
    ],
)
def test_password_strength_strong(password):
    assert password_strength(password) == "strong"


# ==========================
# Boundary tests
# ==========================

def test_password_strength_7_characters():
    assert password_strength("abc1234") == "weak"


def test_password_strength_exactly_8_characters():
    assert password_strength("abc12345") == "strong"


def test_password_strength_more_than_8_characters():
    assert password_strength("abcdefgh123") == "strong"
