from study_ops.cli import main
from study_ops.stats import hardest_cards


def test_hardest_cards_orders_and_skips_box_5():
    progress = {
        "a": {"id": "a", "box": 2, "due": 1},
        "b": {"id": "b", "box": 1, "due": 9},
        "c": {"id": "c", "box": 1, "due": 3},
        "d": {"id": "d", "box": 5, "due": 0},
    }

    assert hardest_cards(progress, 10) == ["c", "b", "a"]
    assert hardest_cards(progress, 0) == []


def test_add_command_appends_once(tmp_path):
    deck = tmp_path / "deck.csv"
    args = ["--deck", str(deck), "add", "ls", "list"]
    lines = []

    assert main(args, out=lines.append) == 0
    assert main(args, out=lines.append) == 1
    assert lines == ["added: ls", "error: duplicate: ls"]
    assert deck.read_text(encoding="utf-8") == "front,back,kind\nls,list,text\n"
