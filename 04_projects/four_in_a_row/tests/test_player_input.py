"""Unit tests for the player_input module."""

import pytest

from four_in_a_row.player_input import get_player_input


@pytest.mark.parametrize("column", ["1", "2", "3", "4", "5", "6", "7"])
def test_get_player_input_accepts_valid_column(monkeypatch, column):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: column)

    # Act
    result = get_player_input()

    # Assert
    assert result == int(column)


def test_get_player_input_accepts_column_with_whitespace(monkeypatch):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: "  3  ")

    # Act
    result = get_player_input()

    # Assert
    assert result == 3


def test_get_player_input_accepts_lowercase_quit(monkeypatch):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: "quit")

    # Act
    result = get_player_input()

    # Assert
    assert result == "QUIT"


@pytest.mark.parametrize("user_input", ["", " ", "\t"])
def test_get_player_input_rejects_empty_input(monkeypatch, user_input):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    # Act
    result = get_player_input()

    # Assert
    assert result == "INVALID_FORMAT"


@pytest.mark.parametrize("user_input", ["hello", "abc", "hello123"])
def test_get_player_input_rejects_text_input(monkeypatch, user_input):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    # Act
    result = get_player_input()

    # Assert
    assert result == "INVALID_FORMAT"


@pytest.mark.parametrize("user_input", ["0", "8", "10", "-1"])
def test_get_player_input_rejects_out_of_range_column(monkeypatch, user_input):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    # Act
    result = get_player_input()

    # Assert
    assert result == "INVALID_FORMAT"


@pytest.mark.parametrize("user_input", ["3.0", "3abc", "2 3"])
def test_get_player_input_rejects_invalid_format(monkeypatch, user_input):
    # Arrange
    monkeypatch.setattr("builtins.input", lambda _: user_input)

    # Act
    result = get_player_input()

    # Assert
    assert result == "INVALID_FORMAT"
