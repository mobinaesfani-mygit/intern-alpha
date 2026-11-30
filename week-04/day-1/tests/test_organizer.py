from organizer import plan_moves, apply_moves


def test_plan_moves(tmp_path):
    folder = tmp_path / "downloads"
    subfolder = folder / "subfolder"
    subfolder.mkdir(parents=True)

    first = folder / "photo.jpg"
    second = subfolder / "photo.jpg"

    first.write_text("first")
    second.write_text("second")

    moves = plan_moves(folder)
    destinations = [move["destination"] for move in moves]

    assert len(moves) == 2
    assert destinations[0] != destinations[1]
    assert all(path.parent.name == "images" for path in destinations)
    assert first.exists()
    assert second.exists()


def test_apply_moves(tmp_path):
    folder = tmp_path / "downloads"
    folder.mkdir()
    file = folder / "photo.jpg"
    file.write_text("image")

    moves = plan_moves(folder)
    apply_moves(moves)

    assert file.exists()

    apply_moves(moves, dry_run=False)

    assert not file.exists()
    assert (folder / "images" / "photo.jpg").exists()