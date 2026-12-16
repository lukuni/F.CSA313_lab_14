#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).

Дүрмийн кодууд (DATA_DICTIONARY.md-ийн мөр бүрээс):
  U1 яг ижил мөр | U2 staff_id өөр хүнд давхар олгогдсон
  C1 заавал талбар хоосон/орлуулагч | C2 заавал бус талбарт орлуулагч утга
  V1 staff_id формат | V2 нэг нүдэнд олон email | V3 email формат | V4 ext_phone 4 орон
  V5 room формат | V6 hire_date YYYY-MM-DD биш/огноо биш | V7 hire_date as-of-оос хойш | V8 updated_at формат
  K1 нэрэнд кирилл бус тэмдэгт | K2 нэрэнд илүү зай | K3 job_title жагсаалтаас гадуур | K4 education жагсаалтаас гадуур
  A1 unit_id лавлахад алга | A2 unit_name лавлахтай таарахгүй
  T1 updated_at < 2024-09-01 (хуучирсан)
"""
import csv
import re
import sys
from collections import Counter
from datetime import date

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ туслах
REQUIRED = ("staff_id", "lastname", "firstname", "unit_id", "unit_name",
            "job_title", "education", "email", "hire_date", "updated_at")
OPTIONAL = ("ext_phone", "room")

JOB_TITLES = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш", "Мэргэжилтэн",
              "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
STALE_BEFORE = date(2024, 9, 1)          # 2 жил: AS_OF-оос 2 жилийн өмнө

# "мэдээлэл байхгүй" — "ү"-г латин "v" г.м.-ээр буруу бичсэн хувилбарыг ч барина
_NO_INFO = re.compile(r"мэдээлэл\s+байхг.й")
_EMAIL = re.compile(r"[^@\s,;]+@[^@\s,;]+\.[^@\s,;.]+")
_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")
_CYR_NAME_CHARS = re.compile(r"[А-Яа-яЁёӨөҮү\- ]*")


def is_placeholder(value):
    """Толины «Дутуу утгын тухай тохиролцоо»: хоосон, зөвхөн зай, '-', '0', 'мэдээлэл байхгүй'."""
    if value is None:
        return True
    s = value.strip()
    return s in ("", "-", "0") or bool(_NO_INFO.fullmatch(s.lower()))


def has_value(value):
    """Validity/Consistency/Accuracy-г зөвхөн утга байгаа үед шалгана (давхар тоолохгүй)."""
    return not is_placeholder(value)


def parse_date(value):
    """'YYYY-MM-DD' бөгөөд бодит огноо бол date, эс бөгөөс None."""
    if not _DATE.fullmatch(value.strip()):
        return None
    try:
        return date.fromisoformat(value.strip())
    except ValueError:
        return None


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    """U1 яг ижил мөр; U2 нэг staff_id өөр овог/нэртэй хүнд олгогдсон (доод мөр нь зөрчил)."""
    found = []
    seen = set()
    owner = {}                       # staff_id -> анх гарсан (овог, нэр)
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
        sid = r["staff_id"].strip()
        person = (r["lastname"].strip(), r["firstname"].strip())
        if sid in owner and owner[sid] != person:
            found.append((n, f"U2 {sid} өөр хүнд давхар олгогдсон ({owner[sid][0]} {owner[sid][1]} ≠ {person[0]} {person[1]})"))
        owner.setdefault(sid, person)
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    """C1 заавал талбар хоосон/орлуулагч; C2 заавал бус талбарт орлуулагч утга ('0', '-', 'мэдээлэл байхгүй', зай)."""
    found = []
    for n, r in rows:
        for col in REQUIRED:
            if is_placeholder(r.get(col)):
                found.append((n, f"C1 {col} утгагүй ({r.get(col)!r})"))
        for col in OPTIONAL:
            v = r.get(col)
            if v is not None and v != "" and is_placeholder(v):
                found.append((n, f"C2 {col} орлуулагч утга ({v!r})"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    found = []
    for n, r in rows:
        sid = r["staff_id"]
        if has_value(sid) and not re.fullmatch(r"S\d{5}", sid):
            found.append((n, f"V1 staff_id формат ({sid!r})"))

        email = r["email"]
        if has_value(email):
            parts = [p for p in re.split(r"[,;\s]+", email.strip()) if p]
            if len(parts) > 1:
                found.append((n, f"V2 нэг нүдэнд {len(parts)} email ({email!r})"))
            elif not _EMAIL.fullmatch(email.strip()):
                found.append((n, f"V3 email формат ({email!r})"))

        phone = r["ext_phone"]
        if has_value(phone) and not re.fullmatch(r"\d{4}", phone):
            found.append((n, f"V4 ext_phone 4 орон биш ({phone!r})"))

        room = r["room"]
        if has_value(room) and not re.fullmatch(r"\d{3}[а-яёөү]?", room):
            found.append((n, f"V5 room формат ({room!r})"))

        hire = r["hire_date"]
        if has_value(hire):
            d = parse_date(hire)
            if d is None:
                found.append((n, f"V6 hire_date YYYY-MM-DD/бодит огноо биш ({hire!r})"))
            elif d > AS_OF:
                found.append((n, f"V7 hire_date as-of ({AS_OF})-оос хойш ({hire})"))

        upd = r["updated_at"]
        if has_value(upd) and parse_date(upd) is None:
            found.append((n, f"V8 updated_at YYYY-MM-DD/бодит огноо биш ({upd!r})"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, r in rows:
        for col in ("lastname", "firstname"):
            v = r[col]
            if not has_value(v):
                continue
            if not _CYR_NAME_CHARS.fullmatch(v):
                bad = "".join(sorted({c for c in v if not _CYR_NAME_CHARS.fullmatch(c)}))
                found.append((n, f"K1 {col}-д кирилл бус тэмдэгт {bad!r} ({v!r})"))
            if v != v.strip() or "  " in v:
                found.append((n, f"K2 {col}-д илүү зай ({v!r})"))
        job = r["job_title"]
        if has_value(job) and job not in JOB_TITLES:
            found.append((n, f"K3 job_title жагсаалтаас гадуур ({job!r})"))
        edu = r["education"]
        if has_value(edu) and edu not in EDUCATION:
            found.append((n, f"K4 education жагсаалтаас гадуур ({edu!r})"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    """units = {"U01": "Компьютерийн ухааны тэнхим", ...}"""
    found = []
    for n, r in rows:
        uid = r["unit_id"]
        if not has_value(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id лавлахад алга ({uid!r})"))
        elif has_value(r["unit_name"]) and r["unit_name"] != units[uid]:
            found.append((n, f"A2 {uid} → '{units[uid]}' байх ёстой, '{r['unit_name']}' байна"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    """T1 updated_at < 2024-09-01 (2 жилээс илүү шинэчлэгдээгүй). 2024-09-01 өөрөө хуучирсан БИШ."""
    found = []
    for n, r in rows:
        d = parse_date(r["updated_at"]) if has_value(r["updated_at"]) else None
        if d is not None and d < STALE_BEFORE:
            found.append((n, f"T1 хуучирсан (updated_at={d})"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    combos = Counter(tuple(r[c] for c in qi) for _, r in rows)
    return [n for n, r in rows if combos[tuple(r[c] for c in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
