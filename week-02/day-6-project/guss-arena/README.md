# project-02   Guess Arena

Guess Arena is a Python terminal game collection. It includes three mini-games:

- Number Guessing
- Rock Paper Scissors
- Hangman

The project focuses on Python functions, modular programming, input validation, random choices, and automated testing.

## Project Structure
```text
guess-arena/
├── main.py
├── number_game.py
├── rps.py
├── hangman.py
├── io_helpers.py
├── tests/
├── docs/
├── README.md
├── pyproject.toml
└── uv.lock
```

## How to Run

Run the project from its main directory:
```bash
uv run main.py
```
The main menu allows the player to choose a game, view the scoreboard, or quit.

## How to Test

Run all tests with:
```bash
uv run pytest -q
```
Latest test result:

30 passed in 0.34s

## Game Rules and Scoring

### 1. Number Guessing

The player tries to find a hidden number. The game gives hints to help the player. The score depends on the game result and remaining attempts.

### 2. Rock Paper Scissors

The player chooses rock, paper, or scissors. The computer makes a random choice. The game follows the classic rules and uses a target number of wins.

### 3. Hangman

The player guesses letters to find a hidden word. The game tracks guessed letters and remaining lives.

### Scoreboard

The scoreboard displays:

- Total points
- Number Guessing wins
- Rock Paper Scissors wins
- Hangman wins

## Main Functions

- "format_scoreboard()": Creates the scoreboard.
- "ask_int()": Gets a valid integer from the player.
- "ask_choice()": Gets a valid menu choice.
- "difficulty_settings()": Returns settings for each difficulty.
- "evaluate_guess()": Checks the player's guess.
- "decide_winner()": Finds the winner in Rock Paper Scissors.
- "mask_word()": Hides letters that have not been guessed.
- "apply_guess()": Checks a guessed letter.
- "is_solved()": Checks if the word is complete.
- "gallows()": Creates the Hangman drawing.


##  What I Learned

- How to organize a Python project into modules.
- How to write and test functions.
- How to validate user input.
- How to use random choices.
- How to write automated tests with pytest.
- How to work with Git and project documentation.
- How to debug errors and improve code step by step.

## AI Usage

I used ChatGPT as a learning and debugging assistant during this project.
It helped me understand some parts of the code, explain programming concepts, and investigate bugs. I reviewed the suggestions, applied changes, and tested the code myself.

## Demo

Note: I couldn't record the gameplay GIF today because the recording conditions were not available.

![rps](docs/rps-game.png)
![number](docs/number-game.png)
![hangman](docs/hangman-game.png)