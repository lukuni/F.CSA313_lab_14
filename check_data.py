import csv
import re
import sys

EMAIL_RE = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def read_rows(path):
    """[(мөрийн_дугаар, dict), ...] буцаана. Толгой = мөр 1, эхний өгөгдөл = мөр 2."""
    with open(path, mode="r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return [(idx, row) for idx, row in enumerate(reader, start=2)]


def find_empty(rows):
    """Хоосон/зөвхөн зайтай талбар бүрд 'Мөр N: <талбар> хоосон' мөрүүдийн жагсаалт."""
    problems = []
    for line_num, row in rows:
        for field, val in row.items():
            if val is None or not val.strip():
                problems.append(f"Мөр {line_num}: {field} хоосон")
    return problems


def find_bad_emails(rows):
    """Утгатай боловч EMAIL_RE-д таарахгүй email бүрд 'Мөр N: email формат буруу — <email>'."""
    problems = []
    for line_num, row in rows:
        email = (row.get("email") or "").strip()
        if email and not EMAIL_RE.fullmatch(email):
            problems.append(f"Мөр {line_num}: email формат буруу — {email}")
    return problems


def find_bad_ages(rows):
    """Утгатай нас бүхэл тоо биш бол 'бүхэл тоо биш', 0 < age < 120 биш бол 'мужаас гадуур'."""
    problems = []
    for line_num, row in rows:
        raw_age = (row.get("age") or "").strip()
        if not raw_age:
            continue
        try:
            age = int(raw_age)
        except ValueError:
            problems.append(f"Мөр {line_num}: age бүхэл тоо биш — {raw_age}")
            continue
        if not (0 < age < 120):
            problems.append(f"Мөр {line_num}: age мужаас гадуур — {age}")
    return problems


def find_duplicate_emails(rows):
    """Ижил email (жижиг үсгээр) 2+ мөрт байвал 'Мөр 2, 13: <email> давхардсан'."""
    seen = {}
    for line_num, row in rows:
        email = (row.get("email") or "").strip().lower()
        if email:
            seen.setdefault(email, []).append(str(line_num))

    problems = []
    for email, lines in seen.items():
        if len(lines) >= 2:
            problems.append(f"Мөр {', '.join(lines)}: {email} давхардсан")
    return problems


def main(path):
    rows = read_rows(path)
    print(f"Мөрийн тоо: {len(rows)}")
    problems = find_empty(rows) + find_bad_emails(rows) + find_bad_ages(rows) + find_duplicate_emails(rows)
    for p in problems:
        print(p)
    print(f"Нийт асуудал: {len(problems)}")


if __name__ == "__main__":
    main(sys.argv[1])
