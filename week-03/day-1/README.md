# Week 03 - Day 1

## What I Built

### 1. List Tools

I created several functions to work with lists:

- Find the maximum value.
- Find the second-largest value.
- Reverse a list without changing the original.
- Remove all occurrences of a value.
- Split a list into smaller chunks.
- Rotate a list.

I also wrote unit tests to check different inputs and edge cases.

### 2. Aliasing

I studied how multiple variables can refer to the same object in memory.

I practiced the differences between:

- Reassignment and in-place modification.
- Shallow copy and deep copy.
- Shared nested lists.
- Reassigning a local variable and modifying the original list.

I also created ASCII memory diagrams to understand these concepts better.

### 3. Tic-Tac-Toe

I built a two-player Tic-Tac-Toe game using Python.

The project includes these functions:

- "new_board()" creates an empty 3x3 board.
- "render()" displays the board.
- "place()" places a mark and returns a new board.
- "winner()" checks rows, columns, and diagonals.
- "is_full()" checks if the board is full.
- "play()" manages the game and player turns.

I also wrote automated tests with "pytest" to check the game logic, invalid moves, and board behavior.

## How to Run

Run the tests:
```bash
.venv/bin/python -m pytest -v
```
Run the Tic-Tac-Toe game:
```bash
uv run python tictactoe.py
```
## What Was Difficult

Understanding the difference between shallow copy and deep copy was challenging at first.

## What I Learned

- How Python lists behave in memory.
- How references and aliases work.
- The difference between shallow copy and deep copy.
- How to avoid changing the original list.
- How to write and run tests with "pytest".
- How to organize a small Python project.
- How to build a simple interactive game.

## AI Used

- Understand Python list behavior, aliasing, and memory references.
- Review the logic of the functions and identify possible edge cases.
- Improve the project documentation.