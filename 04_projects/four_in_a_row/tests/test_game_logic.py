"""Unit tests for the game_logic module."""

from four_in_a_row.game_logic import game_logic


def test_place_piece_in_empty_column():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]

    # Act
    result = game_logic(board, 3, "X")

    # Assert
    assert result == "CONTINUE"
    assert board[5][2] == "X"


def test_reject_move_in_full_column():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]

    for row in range(6):
        board[row][2] = "X"

    original_column = [board[row][2] for row in range(6)]

    # Act
    result = game_logic(board, 3, "O")

    # Assert
    assert result == "INVALID"
    assert [board[row][2] for row in range(6)] == original_column


def test_place_piece_above_existing_piece():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]
    board[5][2] = "X"

    # Act
    result = game_logic(board, 3, "O")

    # Assert
    assert result == "CONTINUE"
    assert board[4][2] == "O"
    assert board[5][2] == "X"


def test_detect_horizontal_win():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]
    board[5][0:3] = ["X", "X", "X"]

    # Act
    result = game_logic(board, 4, "X")

    # Assert
    assert result == "WIN"


def test_detect_vertical_win():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]

    for row in range(3, 6):
        board[row][2] = "X"

    # Act
    result = game_logic(board, 3, "X")

    # Assert
    assert result == "WIN"


def test_detect_diagonal_win_positive_slope():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]

    board[5][0] = "X"

    board[5][1] = "O"
    board[4][1] = "X"

    board[5][2] = "O"
    board[4][2] = "O"
    board[3][2] = "X"

    board[5][3] = "O"
    board[4][3] = "O"
    board[3][3] = "O"

    # Act
    result = game_logic(board, 4, "X")

    # Assert
    assert result == "WIN"


def test_detect_diagonal_win_negative_slope():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]

    board[5][0] = "O"
    board[4][0] = "O"
    board[3][0] = "O"
    board[2][0] = "X"

    board[5][1] = "O"
    board[4][1] = "O"
    board[3][1] = "X"

    board[5][2] = "O"
    board[4][2] = "X"

    # Act
    result = game_logic(board, 4, "X")

    # Assert
    assert result == "WIN"


def test_detect_tie():
    # Arrange
    board = [
        ["O", "X", "O", "X", "O", "X", "O"],
        ["O", "X", "O", "O", "O", "X", "O"],
        ["O", "O", "X", "X", "X", "O", "X"],
        ["X", "X", "O", "O", "O", "X", "X"],
        ["X", "O", "X", "X", "O", "O", "O"],
        ["X", "X", "O", "O", "X", "X", "X"],
    ]

    board[0][0] = "."

    # Act
    result = game_logic(board, 1, "X")

    # Assert
    assert result == "TIE"


def test_continue_when_no_winner():
    # Arrange
    board = [["." for _ in range(7)] for _ in range(6)]
    board[5][0] = "X"
    board[5][1] = "O"

    # Act
    result = game_logic(board, 3, "X")

    # Assert
    assert result == "CONTINUE"
