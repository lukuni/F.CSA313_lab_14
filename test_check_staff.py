"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (check_uniqueness, check_completeness, check_validity,
                         check_consistency, check_accuracy, check_timeliness,
                         k_anonymity, is_placeholder)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def codes(found):
    return [(n, why.split()[0]) for n, why in found]


# ------------------------------------------------------------------ Uniqueness
def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def test_u2_same_id_different_person_lower_row_is_flagged():
    rows = rows_of(row(), row(firstname="Сүх", email="sukh.b@example.edu"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_exact_duplicate_is_only_u1_not_u2():
    rows = rows_of(row(), row())
    assert codes(check_uniqueness(rows)) == [(3, "U1")]


# ------------------------------------------------------------------ Completeness
def test_c1_empty_required_email_is_found():
    assert codes(check_completeness(rows_of(row(email="")))) == [(2, "C1")]


def test_c1_whitespace_only_required_field_is_found():
    assert codes(check_completeness(rows_of(row(lastname="   ")))) == [(2, "C1")]


def test_c2_placeholder_with_latin_v_typo_is_found():
    # "байхгvй" — "ү"-ийн оронд латин "v"
    assert codes(check_completeness(rows_of(row(room="мэдээлэл байхгvй")))) == [(2, "C2")]


def test_c2_zero_and_dash_in_optional_fields_are_found():
    assert codes(check_completeness(rows_of(row(ext_phone="0", room="-")))) == [(2, "C2"), (2, "C2")]


def test_c_clean_row_and_truly_empty_optional_fields_are_not_flagged():
    assert check_completeness(rows_of(row(), row(ext_phone="", room=""))) == []


def test_placeholder_helper():
    for v in ["", "  ", "-", "0", "мэдээлэл байхгүй", "мэдээлэл байхгvй"]:
        assert is_placeholder(v)
    for v in ["304", "Бат", "10", "мэдээлэл"]:
        assert not is_placeholder(v)


# ------------------------------------------------------------------ Validity
def test_v2_two_emails_in_one_cell_are_found():
    for e in ["a@x.edu; b@x.edu", "a@x.edu, b@x.edu", "a@x.edu b@x.edu"]:
        assert codes(check_validity(rows_of(row(email=e)))) == [(2, "V2")]


def test_v3_bad_email_formats_are_found():
    for e in ["a@@x.edu", "ax.edu", "a@example", "a@example.edu."]:
        assert codes(check_validity(rows_of(row(email=e)))) == [(2, "V3")], e


def test_v6_bad_date_formats_and_impossible_dates_are_found():
    for d in ["2019/03/15", "15.03.2019", "2026-13-01"]:
        assert codes(check_validity(rows_of(row(hire_date=d)))) == [(2, "V6")], d


def test_v7_hire_date_after_as_of_boundary():
    assert codes(check_validity(rows_of(row(hire_date="2026-09-02")))) == [(2, "V7")]
    assert check_validity(rows_of(row(hire_date="2026-09-01"))) == []      # яг as-of = зөв


def test_v4_v5_phone_and_room_formats():
    assert codes(check_validity(rows_of(row(ext_phone="123")))) == [(2, "V4")]
    assert codes(check_validity(rows_of(row(room="32а")))) == [(2, "V5")]
    assert check_validity(rows_of(row(room="321а"), row(room="404ө"))) == []


def test_v_clean_row_and_placeholders_are_not_double_counted():
    # хоосон email бол Completeness-ийн зөрчил; Validity дахин тоолохгүй
    assert check_validity(rows_of(row(), row(email="", ext_phone="0", room="-"))) == []


# ------------------------------------------------------------------ Consistency
def test_k1_latin_lookalike_letter_in_name_is_found():
    # "T" нь латин, "Тэмүүлэн"-ийн кирилл "Т" биш
    assert codes(check_consistency(rows_of(row(firstname="Tэмүүлэн")))) == [(2, "K1")]


def test_k2_extra_spaces_in_name_are_found():
    for v in [" Сүх", "Номин ", "Бат  Эрдэнэ"]:
        assert codes(check_consistency(rows_of(row(lastname=v)))) == [(2, "K2")], v


def test_k3_k4_values_outside_controlled_lists_are_found():
    assert codes(check_consistency(rows_of(row(job_title="Лектор")))) == [(2, "K3")]
    for e in ["магистр", "Магистр ", "MSc", "Доктор (Ph.D)", "Бакалавр."]:
        assert codes(check_consistency(rows_of(row(education=e)))) == [(2, "K4")], e


def test_k_clean_rows_including_hyphenated_name_are_not_flagged():
    assert check_consistency(rows_of(row(), row(lastname="Бат-Эрдэнэ", education="Доктор"))) == []


# ------------------------------------------------------------------ Accuracy
def test_a2_unit_name_mismatch_is_found():
    assert codes(check_accuracy(rows_of(row(unit_name="Программ хангамжийн тэнхим")), UNITS)) == [(2, "A2")]


def test_a1_unknown_unit_id_is_found():
    assert codes(check_accuracy(rows_of(row(unit_id="U99")), UNITS)) == [(2, "A1")]


def test_a_clean_rows_match_reference():
    rows = rows_of(row(), row(unit_id="U02", unit_name="Программ хангамжийн тэнхим"))
    assert check_accuracy(rows, UNITS) == []


# ------------------------------------------------------------------ Timeliness
def test_t1_day_before_boundary_is_stale():
    assert codes(check_timeliness(rows_of(row(updated_at="2024-08-31")))) == [(2, "T1")]


def test_t1_boundary_day_itself_is_not_stale():
    assert check_timeliness(rows_of(row(updated_at="2024-09-01"), row())) == []


def test_t1_invalid_date_is_left_to_validity():
    assert check_timeliness(rows_of(row(updated_at="2019/03/15"))) == []


# ------------------------------------------------------------------ k-anonymity
def test_k_anonymity_returns_only_unique_combinations():
    rows = rows_of(row(), row(staff_id="S10002"), row(staff_id="S10003", education="Доктор"))
    assert k_anonymity(rows) == [4]
