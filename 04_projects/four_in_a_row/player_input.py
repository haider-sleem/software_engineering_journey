"""Handle and validate player input for the Four-in-a-Row game."""


def get_player_input():
    """Prompt the player to select a column or quit the game.

    Returns:
        int: The selected column number (1-based).
        str: "QUIT" if the player chooses to exit.
        str: "INVALID_FORMAT" if the input is not accepted.
    """
    print("Enter your column number from 1 to 7 or 'Quit' to exit.")

    column_input = input(">>>  ").strip().upper()

    # Validate the input format.
    valid_columns = ("1", "2", "3", "4", "5", "6", "7")

    if column_input == "QUIT":
        return "QUIT"

    if column_input not in valid_columns:
        return "INVALID_FORMAT"

    return int(column_input)
