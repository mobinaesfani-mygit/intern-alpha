from csv_tools import (read_rows,write_rows,csv_to_json,json_to_csv)


def test_csv_json_round_trip(tmp_path):
    csv_file = tmp_path / "data.csv"
    json_file = tmp_path / "data.json"
    output_csv = tmp_path / "output.csv"

    rows = [{"name": "Ali", "age": "25"},{"name": "Sara", "age": "22"}]
    write_rows(csv_file, rows)
    csv_to_json(csv_file, json_file)
    json_to_csv(json_file, output_csv)

    assert read_rows(output_csv) == rows


def test_excel_bom(tmp_path):
    file = tmp_path / "excel.csv"
    rows = [{"name": "مبینا", "city": "تهران"}]
    write_rows(file, rows, excel=True)
    content = file.read_bytes()

    assert content.startswith(b"\xef\xbb\xbf")


def test_different_dictionary_keys(tmp_path):
    file = tmp_path / "different.csv"
    rows = [{"name": "Ali", "age": "25"},{"name": "Sara", "city": "Tehran"}]
    write_rows(file, rows)
    result = read_rows(file)

    assert result == [{"name": "Ali", "age": "25", "city": ""},{"name": "Sara", "age": "", "city": "Tehran"}]