"""
Chapter 11 — Dynamic Programming
Grokking Algorithms, 2nd Edition

A practical, code-based walkthrough of the chapter.

The story:
1. A thief wants to maximize the value of items in a limited-capacity knapsack.
2. We solve the problem by building solutions to smaller subproblems.
3. We apply the same idea to compare words using:
   - Longest Common Substring
   - Longest Common Subsequence

Dynamic Programming builds solutions to larger problems
using solutions to smaller subproblems.
"""


# ============================================================
# 1. THE KNAPSACK PROBLEM
# ============================================================

# Imagine that you are a thief.
# You have a knapsack that can carry only 4 lb.
# You want to steal the items with the maximum total value.

items = [
    {"name": "Guitar", "weight": 1, "value": 1500},
    {"name": "Stereo", "weight": 4, "value": 3000},
    {"name": "Laptop", "weight": 3, "value": 2000},
]

KNAPSACK_CAPACITY = 4


# ------------------------------------------------------------
# 2. THE SIMPLE SOLUTION
# ------------------------------------------------------------

# One possible solution is to try every combination of items.
# But the number of combinations doubles with every new item.
#
# Time complexity: O(2^n)
#
# This becomes impractical as the number of items grows.


# ------------------------------------------------------------
# 3. DYNAMIC PROGRAMMING — BUILDING THE GRID
# ------------------------------------------------------------


def knapsack(items, capacity):
    """
    Find the maximum value that fits in a knapsack.

    Rows represent items.
    Columns represent knapsack capacities.
    Each cell stores the maximum value achievable
    using the items considered so far.

    Returns:
        A tuple (maximum_value, selected_items, grid).
    """

    number_of_items = len(items)

    # Start with an empty grid.
    # An extra row and column represent zero items
    # and zero capacity.
    grid = [[0] * (capacity + 1) for _ in range(number_of_items + 1)]

    # Fill the grid one item at a time.
    for row in range(1, number_of_items + 1):
        item = items[row - 1]
        item_weight = item["weight"]
        item_value = item["value"]

        for current_capacity in range(capacity + 1):
            # Option 1: Do not take the current item.
            value_without_item = grid[row - 1][current_capacity]

            # Option 2: Take the current item,
            # if it fits in the available capacity.
            if item_weight <= current_capacity:
                remaining_capacity = current_capacity - item_weight

                value_with_item = item_value + grid[row - 1][remaining_capacity]

                # Choose the option with the greater value.
                grid[row][current_capacity] = max(
                    value_without_item,
                    value_with_item,
                )

            else:
                # The item is too heavy.
                # Keep the previous best value.
                grid[row][current_capacity] = value_without_item

    # The bottom-right cell contains the optimal value.
    maximum_value = grid[number_of_items][capacity]

    # Reconstruct which items were selected.
    selected_items = []
    current_capacity = capacity

    for row in range(number_of_items, 0, -1):
        # If the value differs from the row above,
        # the current item contributed to the solution.
        if grid[row][current_capacity] != grid[row - 1][current_capacity]:
            item = items[row - 1]
            selected_items.append(item["name"])
            current_capacity -= item["weight"]

    selected_items.reverse()

    return maximum_value, selected_items, grid


# Let's solve the original problem.
maximum_value, selected_items, knapsack_grid = knapsack(
    items,
    KNAPSACK_CAPACITY,
)

print("KNAPSACK PROBLEM")
print("----------------")
print(f"Maximum value: ${maximum_value}")
print(f"Selected items: {selected_items}")

# Expected result:
# Maximum value: $3500
# Selected items: ['Guitar', 'Laptop']


# ============================================================
# 4. UNDERSTANDING THE KNAPSACK DECISION
# ============================================================

# For every item and capacity, we compare:
#
# 1. The best value without taking the current item.
# 2. The current item's value plus the best value
#    for the remaining capacity.
#
# Formula:
#
# max(
#     value_without_item,
#     item_value + value_of_remaining_capacity
# )
#
# If the item does not fit, we keep the previous value.
#
# Example:
# Laptop:
# - Weight: 3 lb
# - Value: $2000
#
# Knapsack capacity: 4 lb
#
# Remaining capacity = 4 - 3 = 1 lb
#
# The best value for 1 lb is the guitar ($1500).
#
# Therefore:
# Laptop + Guitar = $3500


# ============================================================
# 5. ADDING A NEW ITEM
# ============================================================

# Suppose you discover another item: an iPhone.
# You do not need to change the existing algorithm.
# You simply add another item (another row in the grid).

items_with_iphone = items + [
    {"name": "iPhone", "weight": 1, "value": 2000},
]

new_maximum_value, new_selected_items, _ = knapsack(
    items_with_iphone,
    KNAPSACK_CAPACITY,
)

print("\nADDING A NEW ITEM")
print("-----------------")
print(f"Maximum value: ${new_maximum_value}")
print(f"Selected items: {new_selected_items}")

# Expected maximum value: $4000


# ============================================================
# 6. KNAPSACK — IMPORTANT LIMITATIONS
# ============================================================

# A. Smaller item weights
#
# If an item weighs 0.5 lb, a grid that only represents
# whole-pound capacities is not sufficient.
#
# The grid must use a finer capacity granularity.
#
# B. Fractions of items
#
# This Dynamic Programming solution treats each item
# as an all-or-nothing choice.
#
# It does not handle taking half of an item.
# The chapter explains that a Greedy Algorithm can solve
# the fractional version by taking as much as possible
# of the most valuable item per pound.
#
# C. Dependent items
#
# The chapter's approach assumes discrete subproblems
# whose cost does not change based on other choices.
#
# If choosing one item changes the cost of another,
# this model cannot directly account for that dependency.
#
# D. The knapsack does not have to be completely full.
#
# The goal is maximum value, not maximum weight.


# ============================================================
# 7. OPTIMIZING A TRAVEL ITINERARY
# ============================================================

# Imagine you are visiting London for two days.
#
# You have:
# - A limited amount of time.
# - Places you want to visit.
# - A time cost for each place.
# - A value representing how much you want to visit it.
#
# This is another Knapsack Problem:
#
# Knapsack capacity  -> Available vacation time
# Item weight        -> Time required to visit a place
# Item value         -> How much you want to visit it
#
# You can use the same knapsack() function.
#
# Note:
# The chapter also explains that this model cannot directly
# handle dependent visits, such as travel between London and
# Paris, where visiting one place changes the travel cost of
# visiting others.


# ============================================================
# 8. LONGEST COMMON SUBSTRING
# ============================================================

# Now imagine that someone searches for a word but makes
# a spelling mistake.
#
# They type: "hish"
#
# Which word did they mean?
# - "fish"
# - "vista"
#
# We can compare the longest common substring.
#
# A substring consists of consecutive characters.
#
# hish and fish share "ish" (length 3).
# hish and vista share "is"  (length 2).
#
# Therefore, "fish" is the closer match.


def longest_common_substring(word_a, word_b):
    """
    Find the length and content of the longest common substring.

    Rows represent characters in word_a.
    Columns represent characters in word_b.

    If characters match:
        cell[i][j] = cell[i-1][j-1] + 1

    If they do not match:
        cell[i][j] = 0

    The answer is the largest value anywhere in the grid.
    """

    rows = len(word_a)
    columns = len(word_b)

    # Create an empty grid.
    grid = [[0] * (columns + 1) for _ in range(rows + 1)]

    longest_length = 0
    ending_position = 0

    for i in range(1, rows + 1):
        for j in range(1, columns + 1):
            if word_a[i - 1] == word_b[j - 1]:
                # Matching characters extend the previous substring.
                grid[i][j] = grid[i - 1][j - 1] + 1

                if grid[i][j] > longest_length:
                    longest_length = grid[i][j]
                    ending_position = i

            else:
                # A substring must contain consecutive characters.
                # Therefore, a mismatch resets the value to zero.
                grid[i][j] = 0

    substring = word_a[ending_position - longest_length : ending_position]

    return longest_length, substring, grid


# Compare the two possible words.
typed_word = "hish"

candidate_words = ["fish", "vista"]

print("\nLONGEST COMMON SUBSTRING")
print("-----------------------")

for candidate in candidate_words:
    length, substring, _ = longest_common_substring(
        typed_word,
        candidate,
    )

    print(f"{typed_word} vs {candidate}: {substring!r}, length = {length}")

# Expected:
# hish vs fish: 'ish', length = 3
# hish vs vista: 'is', length = 2


# ============================================================
# 9. LONGEST COMMON SUBSEQUENCE
# ============================================================

# Now suppose the user types:
#
# "fosh"
#
# Which word is closer?
# - "fish"
# - "fort"
#
# The Longest Common Substring gives both comparisons
# a length of 2.
#
# But "fosh" is closer to "fish".
#
# We need a different concept: Longest Common Subsequence.
#
# A subsequence preserves character order,
# but its characters do not have to be consecutive.
#
# Example:
# "fish" and "fosh" share "fsh".


def longest_common_subsequence(word_a, word_b):
    """
    Find the length of the longest common subsequence.

    If characters match:
        cell[i][j] = cell[i-1][j-1] + 1

    If they do not match:
        cell[i][j] = max(
            cell[i-1][j],
            cell[i][j-1]
        )

    Unlike the substring problem, a mismatch does not reset
    the value to zero.
    """

    rows = len(word_a)
    columns = len(word_b)

    # Create an empty grid.
    grid = [[0] * (columns + 1) for _ in range(rows + 1)]

    for i in range(1, rows + 1):
        for j in range(1, columns + 1):
            if word_a[i - 1] == word_b[j - 1]:
                # Matching characters extend the previous result.
                grid[i][j] = grid[i - 1][j - 1] + 1

            else:
                # Keep the better result from:
                # - The cell above.
                # - The cell to the left.
                grid[i][j] = max(
                    grid[i - 1][j],
                    grid[i][j - 1],
                )

    # For this problem, the answer is in the bottom-right cell.
    return grid[rows][columns], grid


typed_word = "fosh"
candidate_words = ["fish", "fort"]

print("\nLONGEST COMMON SUBSEQUENCE")
print("-------------------------")

for candidate in candidate_words:
    length, _ = longest_common_subsequence(
        typed_word,
        candidate,
    )

    print(f"{typed_word} vs {candidate}: length = {length}")

# Expected:
# fosh vs fish: length = 3
# fosh vs fort: length = 2


# ============================================================
# 10. REAL-WORLD APPLICATIONS
# ============================================================

# The chapter mentions several applications of Dynamic Programming:
#
# 1. Biology (Longest Common Subsequence in DNA comparison):
#    Comparing DNA sequences to identify similarities.
#
# 2. Diff tools:
#    Finding differences between files, such as git diff.
#
# 3. String similarity:
#    Levenshtein distance is used in spell-checking
#    and other string-comparison applications.
#
# This file implements Longest Common Substring
# and Longest Common Subsequence, not Levenshtein distance.


# ============================================================
# 11. HOW TO APPROACH A DYNAMIC PROGRAMMING PROBLEM
# ============================================================

# When facing a new problem, ask:
#
# 1. Am I trying to optimize something?
# 2. Is there a constraint?
# 3. Can I divide the problem into discrete subproblems?
# 4. What does each cell in the grid represent?
# 5. What should the rows and columns represent?
# 6. How can I calculate a cell using previously solved subproblems?
#
# There is no universal formula for Dynamic Programming.
# Each problem requires its own way of defining subproblems
# and calculating the cells.


# ============================================================
# 12. CHAPTER RECAP
# ============================================================

# Dynamic Programming:
#
# - Solves a hard problem by breaking it into smaller subproblems.
# - Is useful for optimization problems with constraints.
# - Works when the problem can be broken into discrete
#   subproblems without dependencies that change the
#   cost of one subproblem based on another choice.
# - Commonly uses a grid to represent subproblems.
# - Stores the value being optimized in each cell.
# - Builds larger solutions from smaller solutions.
#
# Important distinction:
#
# Longest Common Substring:
# - Characters must be consecutive.
# - A mismatch resets the cell to zero.
# - Find the largest value anywhere in the grid.
#
# Longest Common Subsequence:
# - Characters must keep their order, but need not be consecutive.
# - A mismatch takes the maximum of the cell above
#   and the cell to the left.
# - The answer is in the bottom-right cell.
#
# There is no single formula that solves every
# Dynamic Programming problem.
