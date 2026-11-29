from file_stats import file_stats


def test_empty_file(tmp_path):
    file = tmp_path / "empty.txt"
    file.write_text("", encoding="utf-8")

    stats = file_stats(file)

    assert stats["lines"] == 0
    assert stats["words"] == 0
    assert stats["chars"] == 0


def test_blank_line(tmp_path):
    file = tmp_path / "blank.txt"
    file.write_text("\n", encoding="utf-8")

    stats = file_stats(file)

    assert stats["lines"] == 1
    assert stats["blank_lines"] == 1


def test_file_without_final_newline(tmp_path):
    file = tmp_path / "sample_fa_en.txt"
    file.write_text("Hello world", encoding="utf-8")

    stats = file_stats(file)

    assert stats["lines"] == 1
    assert stats["words"] == 2
    assert stats["chars"] == 11