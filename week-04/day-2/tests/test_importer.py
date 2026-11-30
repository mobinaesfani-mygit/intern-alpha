import pytest

from importer import import_expenses, CsvImportError


def create_csv(tmp_path, content):
    path = tmp_path / "test.csv"
    path.write_text(content, encoding="utf-8")
    return path


def test_import_valid_rows(tmp_path):
    content = ("date,category,amount,note\n""2026-11-01,food,200,lunch\n""2026-11-02,transport,100,bus\n")

    path = create_csv(tmp_path, content)
    expenses, errors = import_expenses(path)

    assert len(expenses) == 2
    assert errors == []
    assert isinstance(expenses[0]["amount"], int)
    assert expenses[0]["date"].isoformat() == "2026-11-01"


def test_invalid_date_and_amount(tmp_path):
    content = ("date,category,amount,note\n""2026-13-01,food,200,lunch\n""2026-11-02,food,abc,dinner\n")

    path = create_csv(tmp_path, content)
    expenses, errors = import_expenses(path)

    assert len(expenses) == 0
    assert len(errors) == 2
    assert "line 2: invalid date" in errors[0]
    assert "line 3: amount must be a whole number" in errors[1]


def test_unknown_category(tmp_path):
    content = ("date,category,amount,note\n""2026-11-01,gifts,200,birthday\n")

    path = create_csv(tmp_path, content)
    expenses, errors = import_expenses(path)

    assert expenses == []
    assert "unknown category 'gifts'" in errors[0]


def test_negative_amount(tmp_path):
    content = ("date,category,amount,note\n""2026-11-01,food,-200,lunch\n")

    path = create_csv(tmp_path, content)
    expenses, errors = import_expenses(path)

    assert expenses == []
    assert "amount cannot be negative" in errors[0]


def test_wrong_number_of_columns(tmp_path):
    content = ("date,category,amount,note\n""2026-11-01,food,200\n")

    path = create_csv(tmp_path, content)
    expenses, errors = import_expenses(path)

    assert expenses == []
    assert "line 2: expected 4 columns, got 3" in errors[0]


def test_wrong_header(tmp_path):
    content = ("date,type,amount,note\n""2026-11-01,food,200,lunch\n")

    path = create_csv(tmp_path, content)

    with pytest.raises(CsvImportError):
        import_expenses(path)


def test_missing_file(tmp_path):
    path = tmp_path / "missing.csv"

    with pytest.raises(CsvImportError) as err:
        import_expenses(path)

    assert isinstance(err.value.__cause__, FileNotFoundError)


def test_messy_expenses_file():
    from pathlib import Path

    path = Path(__file__).parent.parent / "messy_expenses.csv"
    expenses, errors = import_expenses(path)

    assert len(expenses) == 14
    assert len(errors) == 5
    assert errors[0].startswith("line 6:")
    assert errors[2].startswith("line 10:")
    assert errors[4].startswith("line 17:")