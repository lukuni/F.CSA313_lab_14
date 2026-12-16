# Ажил 2: Prompt ба AI-ийн түүхий гаралт

- **AI:** ChatGPT (GPT-6, OpenAI)
- **Огноо:** 2026-12-16

---

## Туршилт А: ЗӨВХӨН код (docstring-гүй) → `tests_ai_code_only/test_validators.py`

### Prompt

```
Доорх Python кодын pytest тестүүдийг бич. Импорт: from validators import is_valid_email, password_strength
Зөвхөн нэг бүтэн test_validators.py файл гарга.

def is_valid_email(email):
    if "@" not in email:
        return False
    if email.endswith("@test.com"):
        return False
    return True


def password_strength(pw):
    if len(pw) < 8:
        return "weak"
    has_digit = any(c.isdigit() for c in pw)
    has_alpha = any(c.isalpha() for c in pw)
    if has_digit and has_alpha:
        return "strong"
    return "medium"
```

### AI-ийн хариулт (засваргүй)

```python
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
```

**Ажиглалт:** Спецификацигүй үед AI кодын одоогийн үйлдлийг үнэн гэж үзсэн: `("@", True)` гэж бичсэн
(спецификациар `"@"` хүчингүй). `a@@b.com`, `a@bcom`, `@b.com` кейсүүд огт байхгүй.

---

## Туршилт Б: БҮТЭН файл (спецификаци + код) → `tests_ai/test_validators.py`

### Prompt

```
Чи QA инженер. Доорх Python модулийн pytest тестүүдийг бич.

Модулийн docstring нь СПЕЦИФИКАЦИ, функцүүд нь хэрэгжүүлэлт.
Дүрэм:
- Код спецификациас зөрвөл тестийг СПЕЦИФИКАЦИЙН дагуу бич (кодын одоогийн үр дүнд бүү тааруул).
- Спецификацийн заалт бүрийг шалга: '@' яг нэг, '@'-ийн дараа '.', '@'-ийн өмнө хоосон биш,
  test.com домэйн, password_strength-ийн weak/medium/strong ба 8 тэмдэгтийн зааг.
- Тест бүр нэг зүйл шалгадаг, ойлгомжтой нэртэй байх.
- Импорт: from validators import is_valid_email, password_strength
- Зөвхөн нэг бүтэн test_validators.py файл гарга.

(+ validators.py-ийн бүтэн агуулга, docstring-тэй нь)
```

### AI-ийн хариулт (засваргүй)

```python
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
```

> Анхаарах зүйл: Эдгээр тестүүд таны тодорхойлсон email-ийн спецификацийг шалгана. Одоогийн `is_valid_email()` хэрэгжүүлэлт `@`-ийн тоо, цэг болон хоосон local-part-ийг шалгахгүй тул зарим тест амжилтгүй болно. Энэ нь зориудынх бөгөөд кодыг спецификацид нийцүүлэх шаардлагатайг илрүүлнэ.

**Ажиглалт:** Спецификаци өгөхөд AI `a@@b.com`, `@b.com`, `a@bcom` кейсүүдийг нэмж, кодын 3 зөрүүг илрүүлэх тест бичсэн.
Харин `A@TEST.COM`, `a@.com`, `x@sub.test.com` зэрэг тодорхойгүй кейсийг тестлээгүй.
