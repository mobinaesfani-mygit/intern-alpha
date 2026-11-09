def new_board():
    """Create a new empty 3x3 board."""
    return [
        [" ", " ", " "],
        [" ", " ", " "],
        [" ", " ", " "],
    ]


def render(board):
    """Return the board as a printable string."""
    lines = []

    for row_index, row in enumerate(board):
        cells = []

        for col_index, cell in enumerate(row):
            if cell == " ":
                cell = str(row_index * 3 + col_index + 1)

            cells.append(cell)

        lines.append(" | ".join(cells))

        if row_index < 2:
            lines.append("--+---+--")

    return "\n".join(lines)


def place(board, row, col, mark):
    """Return a new board with the mark placed, or None if invalid."""
    if not (0 <= row < 3 and 0 <= col < 3):
        return None

    if board[row][col] != " ":
        return None

    new_board_copy = [current_row.copy() for current_row in board]
    new_board_copy[row][col] = mark

    return new_board_copy


def winner(board):
    """Return the winning mark, or None if there is no winner."""
    lines = []

    # Rows
    lines.extend(board)

    # Columns
    for col in range(3):
        lines.append([board[row][col] for row in range(3)])

    # Diagonals
    lines.append([board[i][i] for i in range(3)])
    lines.append([board[i][2 - i] for i in range(3)])

    for line in lines:
        if line[0] != " " and line[0] == line[1] == line[2]:
            return line[0]

    return None


def is_full(board):
    """Return True if there are no empty cells."""
    return all(cell != " " for row in board for cell in row)


def play():
    """Run a two-player Tic-Tac-Toe game in the terminal."""
    board = new_board()
    current_mark = "X"

    while True:
        print()
        print(render(board))

        choice = input(f"{current_mark}, choose a cell (1-9): ")

        try:
            cell = int(choice)
        except ValueError:
            print("Please enter a number from 1 to 9.")
            continue

        if not 1 <= cell <= 9:
            print("Invalid cell. Choose a number from 1 to 9.")
            continue

        row, col = divmod(cell - 1, 3)
        updated_board = place(board, row, col, current_mark)

        if updated_board is None:
            print("This cell is already occupied. Try again.")
            continue

        board = updated_board

        game_winner = winner(board)

        if game_winner:
            print()
            print(render(board))
            print(f"{game_winner} wins!")
            break

        if is_full(board):
            print()
            print(render(board))
            print("It's a draw!")
            break

        current_mark = "O" if current_mark == "X" else "X"


if __name__ == "__main__": play()