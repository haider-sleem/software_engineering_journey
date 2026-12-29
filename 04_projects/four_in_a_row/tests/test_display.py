"""Unit tests for the display module."""

import pytest

from four_in_a_row.display import display_board


def test_display_board_prints_rows(capsys):
    # Arrange
    board = [
        ["X", "O", "."],
        [".", "X", "O"],
    ]

    # Act
    display_board(board)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == "X  O  .\n.  X  O\n\n1  2  3\n"


def test_display_board_prints_column_numbers(capsys):
    # Arrange
    board = [
        [".", ".", "."],
        [".", ".", "."],
    ]

    # Act
    display_board(board)
    captured = capsys.readouterr()

    # Assert
    assert captured.out.endswith("1  2  3\n")


def test_display_board_prints_empty_board(capsys):
    # Arrange
    board = [
        [".", ".", "."],
        [".", ".", "."],
    ]

    # Act
    display_board(board)
    captured = capsys.readouterr()

    # Assert
    assert captured.out == ".  .  .\n.  .  .\n\n1  2  3\n"


@pytest.mark.parametrize("column_count", [3, 5, 7, 9])
def test_display_board_supports_different_column_counts(capsys, column_count):
    # Arrange
    board = [["."] * column_count]

    # Act
    display_board(board)
    captured = capsys.readouterr()

    # Assert
    expected_columns = "  ".join(str(column) for column in range(1, column_count + 1))

    assert captured.out.endswith(expected_columns + "\n")
