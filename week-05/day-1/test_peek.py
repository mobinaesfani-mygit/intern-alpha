from pathlib import Path

from http_peek import peek_report

SAMPLES = Path(__file__).parent / "samples"


def read_sample(filename):
    return (SAMPLES / filename).read_text(encoding="utf-8")


def test_ok():
    report = peek_report(read_sample("ok.txt"))
    assert report[0] == "status: 200 (success)"


def test_not_found():
    report = peek_report(read_sample("not_found.txt"))
    assert report[0] == "status: 404 (client error)"


def test_moved():
    report = peek_report(read_sample("moved.txt"))
    assert report[0] == "status: 301 (redirect)"


def test_unavailable():
    report = peek_report(read_sample("unavailable.txt"))
    assert report[0] == "status: 503 (server error)"


def test_liar():
    report = peek_report(read_sample("liar.txt"))
    assert report[0] == "status: 200 (success)"
