"""
Лаб 14, Ажил 4: synthetic хэрэглэгчийн өгөгдлийн чанарын шалгалт.

Ажиллуулах:  python check_data.py users.csv
Шалгах зүйл: мөрийн тоо, хоосон талбар, и-мэйлийн формат, и-мэйлийн давхардал,
             насны муж (0 < age < 120, бүхэл тоо).
Мөрийн дугаар: толгой мөр = 1, эхний өгөгдлийн мөр = 2 (Ажил 5-ын адил).

Тэмдэглэл: энэ скриптийг Claude (Anthropic) бичсэн. README.md → Ажил 4-ийг үз.
"""
import csv
import re
import sys
from collections import defaultdict

EMAIL_RE = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")


def main(path):
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(enumerate(csv.DictReader(f), start=2))   # толгой = мөр 1

    problems = 0
    print(f"Мөрийн тоо: {len(rows)}")

    emails = defaultdict(list)          # email -> [мөрийн дугаарууд]
    for n, r in rows:
        # 1. хоосон талбар
        for col, val in r.items():
            if val is None or val.strip() == "":
                print(f"Мөр {n}: {col} хоосон")
                problems += 1

        # 2. и-мэйлийн формат (утга байгаа үед л)
        email = (r.get("email") or "").strip()
        if email != "" and EMAIL_RE.fullmatch(email) is None:
            print(f"Мөр {n}: email формат буруу — {email}")
            problems += 1

        # 3. нас: бүхэл тоо, 0 < age < 120 (утга байгаа үед л)
        age_text = (r.get("age") or "").strip()
        if age_text != "":
            try:
                age = int(age_text)
                if not (0 < age < 120):
                    print(f"Мөр {n}: age={age} — мужаас гадуур")
                    problems += 1
            except ValueError:
                print(f"Мөр {n}: age={age_text} — бүхэл тоо биш")
                problems += 1

        # 4. давхардлыг шалгахын тулд и-мэйлийг хадгална
        if email != "":
            emails[email.lower()].append(n)

    # 5. давхардсан и-мэйл
    for e, ns in emails.items():
        if len(ns) > 1:
            print(f"Мөр {', '.join(map(str, ns))}: {e} давхардсан")
            problems += 1

    print(f"Нийт асуудал: {problems}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Хэрэглээ: python check_data.py users.csv")
    main(sys.argv[1])