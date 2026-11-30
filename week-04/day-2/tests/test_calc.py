import pytest
from calc import parse, compute
from calc import CalcError, ParseError, MathError




def test_parse_addition():
    assert parse("12 + 4") == (12.0, "+", 4.0)


def test_parse_decimal():
    assert parse("12.5 * 4") == (12.5, "*", 4.0)


def test_parse_persian_numbers():
    assert parse("۷ + ۳") == (7.0, "+", 3.0)


def test_parse_arabic_numbers():
    assert parse("٧ + ٣") == (7.0, "+", 3.0)


def test_parse_wrong_number_of_parts():
    with pytest.raises(ParseError):
        parse("5 +")


def test_parse_invalid_number():
    with pytest.raises(ParseError) as err:
        parse("hello + 4")

    assert isinstance(err.value.__cause__, ValueError)


def test_parse_unknown_operator():
    with pytest.raises(ParseError):
        parse("3 plus 4")



def test_parse_error_is_calc_error():
    assert issubclass(ParseError, CalcError)


def test_math_error_is_calc_error():
    assert issubclass(MathError, CalcError)



def test_compute_addition():
    assert compute(5, "+", 3) == 8


def test_compute_subtraction():
    assert compute(5, "-", 3) == 2


def test_compute_multiplication():
    assert compute(5, "*", 3) == 15


def test_compute_division():
    assert compute(10, "/", 2) == 5


def test_compute_division_by_zero():
    with pytest.raises(MathError, match="division by zero"):
        compute(10, "/", 0)


def test_compute_unknown_operator():
    with pytest.raises(MathError):
        compute(5, "%", 2)