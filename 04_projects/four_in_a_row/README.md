# Four-in-a-Row

A command-line implementation of the classic Four-in-a-Row game using Python.

## How to Play

- The game is played by two players: **X** and **O**.
- The game board consists of 6 rows and 7 columns.
- Players take turns selecting a column by entering a number from 1 to 7.
- Each piece occupies the lowest available position in the selected column.
- The first player to connect **four pieces** horizontally, vertically, or diagonally wins.
- If the board is full and neither player has connected four pieces, the game ends in a tie.
- Enter `Quit` at any time during your turn to exit the game.

## Requirements

- Python 3.12 or later

## How to Run

From the `04_projects` directory, run:

```bash
python -m four_in_a_row.main
```

## Project Structure

```text
four_in_a_row/
├── __init__.py
├── main.py
├── display.py
├── game_logic.py
├── player_input.py
├── README.md
└── tests/
    ├── __init__.py
    ├── test_display.py
    ├── test_game_logic.py
    └── test_player_input.py
```

## Running Tests

From the project root directory:

```bash
pytest 04_projects/four_in_a_row/tests/ -v
```

## Technologies

- Python
- pytest
- Git
