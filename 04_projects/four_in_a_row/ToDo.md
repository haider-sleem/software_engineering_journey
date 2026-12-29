# Future Improvements — Four-in-a-Row

This file tracks potential future improvements and refactoring ideas for the Four-in-a-Row project.

## 1. Object-Oriented Refactoring

- [ ] Refactor the game using Object-Oriented Programming (OOP).
- [ ] Introduce appropriate classes to organize game state and behavior.
- [ ] Review the existing module structure and responsibilities after the refactoring.

## 2. Configurable Game Board

- [ ] Make the game board dimensions configurable.
- [ ] Allow players to choose the number of rows at the beginning of the game.
- [ ] Allow players to choose the number of columns at the beginning of the game.
- [ ] Validate the selected board dimensions.

## 3. Configurable Winning Condition

- [ ] Allow players to choose the number of consecutive pieces required to win (e.g., 3, 4, 5, or more).
- [ ] Update the game logic to support different winning conditions.
- [ ] Ensure the selected winning condition is compatible with the board dimensions.
- [ ] Update and expand unit tests to cover different board sizes and winning conditions.

## 4. Game Settings and Input Validation

- [ ] Add input validation for game settings.
- [ ] Prevent invalid or incompatible board dimensions and winning conditions.
- [ ] Provide clear error messages and allow players to re-enter invalid settings.

## 5. Game Flow Improvements

- [ ] Add an option to restart the game without restarting the application.
- [ ] Allow players to start a new game after a win or tie.

## 6. Score Tracking

- [ ] Track the number of wins for each player.
- [ ] Display the current scores between games.
- [ ] Preserve scores when restarting a game within the same session.

## 7. Configurable Player Symbols

- [ ] Allow players to choose their symbols instead of using fixed X and O symbols.
- [ ] Validate that the selected symbols are distinct and acceptable.
- [ ] Update the display and game logic to support configurable symbols.
