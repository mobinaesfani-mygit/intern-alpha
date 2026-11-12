from rpn import evaluate_rpn


def test_addition():
    assert evaluate_rpn("3 4 +") == 7.0


def test_subtraction():
    assert evaluate_rpn("10 3 -") == 7.0


def test_multiplication():
    assert evaluate_rpn("3 4 *") == 12.0


def test_division():
    assert evaluate_rpn("4 2 /") == 2.0


def test_subtraction_order():
    assert evaluate_rpn("3 10 -") == -7.0


def test_division_order():
    assert evaluate_rpn("2 8 /") == 0.25


def test_multiple_operations():
    assert evaluate_rpn("5 1 2 + 4 * + 3 -") == 14.0


def test_nested_operations():
    assert evaluate_rpn("2 3 4 * +") == 14.0


def test_negative_numbers():
    assert evaluate_rpn("-5 3 +") == -2.0


def test_decimal_numbers():
    assert evaluate_rpn("5.5 2.5 +") == 8.0


def test_zero_result():
    assert evaluate_rpn("5 5 -") == 0.0


def test_single_operand():
    assert evaluate_rpn("7") == 7.0


def test_empty_expression():
    try:
        evaluate_rpn("")
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_not_enough_operands():
    try:
        evaluate_rpn("1 +")
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_too_many_operands():
    try:
        evaluate_rpn("1 2")
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_division_by_zero():
    try:
        evaluate_rpn("4 0 /")
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_unknown_operator():
    try:
        evaluate_rpn("2 3 &")
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_extra_operator():
    try:
        evaluate_rpn("1 2 + +")
        assert False, "Expected ValueError"
    except ValueError:
        assert True


def test_multiple_remaining_operands():
    try:
        evaluate_rpn("1 2 3")
        assert False, "Expected ValueError"
    except ValueError:
        assert True