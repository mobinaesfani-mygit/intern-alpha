from answer_check import(normalize_digits,normalize_letters,squeeze_spaces,normalize)

def test_normalize_digits():
    """Asserts that pass on a correct normalize digits and fail on a broken one."""
    assert not normalize_digits("") == "2"
    assert normalize_digits("33") == "33"
    assert normalize_digits("۱۲") == "12"

def test_normalize_letters():
    """Asserts that pass on a correct normalize letters and fail on a broken one."""
    assert normalize_letters("") == ""
    assert not normalize_letters("اب") == "آب"
    assert normalize_letters("كتاب") == "کتاب"
    assert normalize_letters("علي") == "علی"
    assert normalize_letters("abc") == "abc"


def test_squeeze_spaces():
    """Asserts that pass on a correct  squeeze spaces and fail on a broken one."""
    assert squeeze_spaces("") == ""
    assert squeeze_spaces(" hi  mobina ") == "hi mobina"  
    assert squeeze_spaces("Hi\tMobina") == "Hi Mobina"

def test_normalize():
    assert normalize("") == ""
    assert normalize("MOBINA") == "mobina"
    assert normalize("علي كتاب ") == "علی کتاب"
    assert normalize("Mobina١٢٣") == "mobina123"

print("All tests passed!")    