from study_ops.cli import main


def test_sync_review_report(tmp_path):
    deck = tmp_path / "deck.csv"
    deck.write_text(
        "front,back,kind\ngit,commit,text\n2+2,4,number\nbad\n", encoding="utf-8"
    )
    base = [
        "--deck",
        str(deck),
        "--state",
        str(tmp_path / "state.json"),
        "--today",
        "10",
    ]
    answers = {"git > ": "commit", "2+2 > ": "4"}
    lines = []

    assert main([*base, "sync"], out=lines.append) == 0
    assert lines == ["line 4: expected 2 or 3 columns", "added 2 cards, 1 errors"]

    lines.clear()
    assert main([*base, "review"], ask=answers.get, out=lines.append) == 0
    assert lines == ["asked 2, first try 2, recovered 0, missed 0"]

    lines.clear()
    assert main([*base, "report"], out=lines.append) == 0
    assert "box 2: 2" in lines
    assert lines[-1] == "next 7 days: 0 0 2 0 0 0 0"


def test_missing_deck_is_an_error(tmp_path):
    lines = []

    assert main(["--deck", str(tmp_path / "no.csv"), "report"], out=lines.append) == 1
    assert lines[0].startswith("error: ")
