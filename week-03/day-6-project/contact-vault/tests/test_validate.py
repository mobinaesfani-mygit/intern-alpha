from validate import (
    clean_name,
    is_valid_email,
    normalize_phone,
    parse_tags,
    to_ascii_digits,
)


def test_ascii_digits_convert_persian():
    assert to_ascii_digits("۰۱۲۳") == "0123"


def test_ascii_digits_convert_arabic():
    assert to_ascii_digits("٠١٢٣") == "0123"


def test_ascii_digits_keep_ascii():
    assert to_ascii_digits("123") == "123"


def test_phone_plain():
    assert normalize_phone("09121234567") == "09121234567"


def test_phone_with_spaces_and_dash():
    assert normalize_phone("0912-123 4567") == "09121234567"


def test_phone_international_plus98():
    assert normalize_phone("+98 912 123 4567") == "09121234567"


def test_phone_international_0098():
    assert normalize_phone("00989121234567") == "09121234567"


def test_phone_persian_digits():
    assert normalize_phone("۰۹۱۲۱۲۳۴۵۶۷") == "09121234567"


def test_phone_arabic_digits():
    assert normalize_phone("٠٩١٢١٢٣٤٥٦٧") == "09121234567"


def test_phone_without_leading_zero():
    assert normalize_phone("9121234567") == "09121234567"


def test_phone_invalid_length():
    assert normalize_phone("0912123") is None


def test_phone_invalid_prefix():
    assert normalize_phone("08121234567") is None


def test_email_valid():
    assert is_valid_email("mina@example.com")


def test_email_subdomain():
    assert is_valid_email("mina@mail.example.com")


def test_email_without_at():
    assert not is_valid_email("mina.example.com")


def test_email_multiple_at():
    assert not is_valid_email("m@ina@example.com")


def test_email_empty_local():
    assert not is_valid_email("@example.com")


def test_email_empty_domain():
    assert not is_valid_email("mina@")


def test_email_domain_without_dot():
    assert not is_valid_email("mina@example")


def test_email_domain_dot_at_edges():
    assert not is_valid_email("mina@.example.com")
    assert not is_valid_email("mina@example.com.")


def test_email_with_spaces():
    assert not is_valid_email("mina @example.com")


def test_clean_name_collapses_spaces():
    assert clean_name("  mina   rahimi ") == "Mina Rahimi"


def test_clean_name_title_case():
    assert clean_name("mINA rAHIMI") == "Mina Rahimi"


def test_clean_name_empty():
    assert clean_name("   ") is None


def test_clean_name_single_word():
    assert clean_name("mina") == "Mina"


def test_parse_tags_lower_unique_sorted():
    assert parse_tags("IELTS, student,, ielts") == ["ielts", "student"]


def test_parse_tags_none():
    assert parse_tags(None) == []


def test_parse_tags_list():
    assert parse_tags(["Work", " work ", "Friend"]) == ["friend", "work"]


def test_parse_tags_empty_values():
    assert parse_tags(" , , ") == []
