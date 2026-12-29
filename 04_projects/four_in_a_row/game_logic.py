"""Game logic for the Four-in-a-Row game."""


def game_logic(board, col, player):
    """Apply a player's move and determine the game state.

    Args:
        board: The game board represented as a 2D list.
        col: The selected column number (1-based).
        player: The current player's symbol.

    Returns:
        str: "INVALID" if the selected column is full,
            "WIN" if the move creates four consecutive symbols,
            "TIE" if the board is full without a winner,
            or "CONTINUE" if the game can proceed.
    """
    # Define the four directions needed to check all possible winning lines.
    winning_directions = [
        (0, 1),
        (1, 0),
        (1, 1),
        (1, -1),
    ]

    rows = len(board)
    cols = len(board[0])
    col_index = col - 1

    # Place the player's symbol in the lowest available position.
    for row in range(rows - 1, -1, -1):
        if board[row][col_index] == ".":
            board[row][col_index] = player
            break
    else:
        return "INVALID"

    # Check whether the move creates a winning line in any direction.
    for row_direction, col_direction in winning_directions:
        next_row = row + row_direction
        next_col = col_index + col_direction
        consecutive_count = 1

        while 0 <= next_row < rows and 0 <= next_col < cols:
            if board[next_row][next_col] == player:
                consecutive_count += 1
                next_row += row_direction
                next_col += col_direction
            else:
                break

        if consecutive_count >= 4:
            return "WIN"

        previous_row = row - row_direction
        previous_col = col_index - col_direction

        while 0 <= previous_row < rows and 0 <= previous_col < cols:
            if board[previous_row][previous_col] == player:
                consecutive_count += 1
                previous_row -= row_direction
                previous_col -= col_direction
            else:
                break

        if consecutive_count >= 4:
            return "WIN"

    # Determine whether the game has ended in a tie.
    if "." not in board[0]:
        return "TIE"

    return "CONTINUE"
