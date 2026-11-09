import pytest

from tictactoe import (new_board, render, place, winner, is_full)


def test_new_board():
    board = new_board()

    assert len(board) == 3
    assert all(len(row) == 3 for row in board)
    assert all(cell == " " for row in board for cell in row)


def test_new_board_does_not_use_shared_rows():
    board = new_board()
    board[0][0] = "X"

    assert board[1][0] == " "
    assert board[2][0] == " "


def test_render_empty_board():
    board = new_board()

    result = render(board)

    assert "1 | 2 | 3" in result
    assert "4 | 5 | 6" in result
    assert "7 | 8 | 9" in result


def test_render_with_marks():
    board = place(new_board(), 0, 0, "X")

    assert render(board).startswith("X | 2 | 3")


def test_place_returns_new_board():
    board = new_board()

    updated = place(board, 0, 0, "X")

    assert updated is not None
    assert updated is not board
    assert updated[0][0] == "X"


def test_place_does_not_change_original_board():
    board = new_board()

    place(board, 0, 0, "X")

    assert board[0][0] == " "


def test_place_does_not_change_nested_rows():
    board = new_board()

    updated = place(board, 0, 0, "X")

    assert updated[1] is not board[1]
    assert updated[2] is not board[2]


@pytest.mark.parametrize(
    "row, col",
    [
        (-1, 0),
        (0, -1),
        (3, 0),
        (0, 3),
    ],
)
def test_place_out_of_range(row, col):
    assert place(new_board(), row, col, "X") is None


def test_place_on_occupied_cell():
    board = place(new_board(), 0, 0, "X")

    assert place(board, 0, 0, "O") is None


def test_winner_row():
    board = [
        ["X", "X", "X"],
        ["O", " ", "O"],
        [" ", " ", " "],
    ]

    assert winner(board) == "X"


def test_winner_column():
    board = [
        ["O", "X", " "],
        ["O", "X", " "],
        ["O", " ", " "],
    ]

    assert winner(board) == "O"


def test_winner_main_diagonal():
    board = [
        ["X", "O", " "],
        ["O", "X", " "],
        [" ", " ", "X"],
    ]

    assert winner(board) == "X"


def test_winner_other_diagonal():
    board = [
        [" ", "O", "X"],
        ["O", "X", " "],
        ["X", " ", " "],
    ]

    assert winner(board) == "X"


def test_no_winner():
    board = [
        ["X", "O", "X"],
        ["X", "O", "O"],
        ["O", "X", "X"],
    ]

    assert winner(board) is None


def test_is_full():
    board = [
        ["X", "O", "X"],
        ["X", "O", "O"],
        ["O", "X", "X"],
    ]

    assert is_full(board) is True


def test_is_not_full():
    board = new_board()

    assert is_full(board) is False