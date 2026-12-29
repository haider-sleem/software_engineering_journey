"""Display the game board and column numbers for Four-in-a-Row."""


def display_board(board):
    """Print the game board followed by its column numbers.

    Args:
        board: The game board represented as a 2D list.
    """
    # Display each row of the game board.
    for row in board:
        print("  ".join(row))

    # Display the column numbers below the board.
    print()
    print("  ".join(str(column) for column in range(1, len(board[0]) + 1)))
