"""Main module for the Four-in-a-Row game."""

from four_in_a_row.display import display_board
from four_in_a_row.game_logic import game_logic
from four_in_a_row.player_input import get_player_input

# Define the game board dimensions.
COLUMNS = 7
ROWS = 6


def main():
    """Run the Four-in-a-Row game.

    Initialize the game board, manage player turns,
    process player input, and handle game-ending conditions.
    """
    # Initialize the game board and the starting player.
    board = [["." for _ in range(COLUMNS)] for _ in range(ROWS)]
    print()
    print("Welcome to Four-in-a-Row!")
    print("The first player to connect four pieces in a row wins.")
    print()
    current_player = "X"

    # Continue the game until a player wins, the game ends in a tie,
    # or a player chooses to quit.
    while True:
        display_board(board)

        # Keep asking for input until the player makes a valid move.
        while True:
            print(f"Current player is {current_player}")
            column_input = get_player_input()

            # Handle invalid input format.
            if column_input == "INVALID_FORMAT":
                print(
                    "INVALID INPUT! Enter your column number "
                    "from 1 to 7 or 'Quit' to exit."
                )
                continue

            # Exit the game if the player chooses to quit.
            if column_input == "QUIT":
                print("Thanks for playing!")
                return

            # Process the player's move.
            result = game_logic(board, column_input, current_player)

            # Handle a move in a full column.
            if result == "INVALID":
                print(f"INVALID INPUT! Column number {column_input} is full.\n")
                continue

            # Handle a winning move.
            if result == "WIN":
                display_board(board)
                print(f"Player {current_player} wins.")
                return

            # Handle a tie.
            if result == "TIE":
                display_board(board)
                print("Tie! No winner.")
                return

            # Switch to the other player after a valid move.
            current_player = "O" if current_player == "X" else "X"
            break


if __name__ == "__main__":
    main()
