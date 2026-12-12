# Chapter 11 — Dynamic Programming

> *Grokking Algorithms, 2nd Edition — Aditya Bhargava*

## 1. What Is Dynamic Programming?

Dynamic Programming (DP) is an algorithmic technique that solves a complex problem by breaking it into smaller subproblems and building up their solutions to solve the original problem.

It is especially useful when:
- You need to optimize something under a constraint.
- The problem can be divided into discrete subproblems.
- Solutions to smaller subproblems can help solve larger ones.

The chapter demonstrates this technique using the Knapsack Problem and string-comparison problems.

---

## 2. The Knapsack Problem

You have a knapsack with a limited capacity and several items. Each item has:
- A weight.
- A value.

Your goal is to choose items that maximize the total value without exceeding the knapsack's capacity.

### The Simple Solution

Try every possible combination of items and choose the most valuable one.

This takes **O(2ⁿ)** time because every additional item doubles the number of possible combinations.

Dynamic Programming provides a more efficient way to find the optimal solution.

### Building the DP Grid

For the knapsack problem:
- **Rows:** The available items.
- **Columns:** Different knapsack capacities.
- **Cells:** The maximum value achievable for each subproblem.

Each row introduces one additional item. Each cell considers the best solution using the items available up to that row.

### The Decision at Each Cell

For every item and capacity, compare two possibilities:

1. **Don't take the item:** Keep the maximum value from the row above.
2. **Take the item:** Add its value to the best solution for the remaining capacity.

The cell stores the better result:

`max(value_without_item, item_value + value_of_remaining_capacity)`

If the item is too heavy, keep the previous maximum value.

### Why Smaller Capacities Matter

Smaller-capacity solutions are necessary because taking an item may leave unused capacity.

You can use the previously calculated solution for that remaining capacity to determine whether adding another item improves the total value.

### Important Properties

- The algorithm builds solutions progressively.
- Adding a new item requires adding a new row; previous rows do not need to be recalculated.
- The maximum value in a column never decreases as more items are considered.
- Changing the order of rows does not change the optimal answer.
- For this problem, filling the grid column-wise instead of row-wise also works.
- The optimal solution does not necessarily fill the knapsack completely.

---

## 3. Knapsack Problem — Important Limitations

### Adding Items with Smaller Weights

The grid must represent the capacity granularity required by the problem.

For example, if the existing columns represent whole pounds, adding an item weighing 0.5 lb may require a finer-grained grid because the algorithm needs to look up solutions for capacities such as 3.5 lb.

### Taking Fractions of Items

The chapter's Dynamic Programming solution treats each item as an all-or-nothing choice.

It cannot directly solve the version where you can take fractions of an item.

A Greedy Algorithm is suitable for that version: take as much as possible of the most valuable item per pound, then continue with the next most valuable item.

### Items That Depend on Each Other

The chapter's approach assumes that subproblems are discrete and independent.

If choosing one item changes the cost or value of another item, the problem cannot be modeled directly using this approach.

The chapter illustrates this with travel between London and Paris: visiting one location changes the travel cost of visiting other locations.

---

## 4. Optimizing a Travel Itinerary

The Knapsack Problem can model a travel-planning problem:

- Available vacation time represents knapsack capacity.
- Places to visit represent items.
- Time required to visit each place represents weight.
- How much you want to visit each place represents value.

The goal is to maximize the total value of the selected places within the available time.

This is another example of optimization under a constraint.

---

## 5. Longest Common Substring

Dynamic Programming can also solve string-comparison problems.

Suppose a user types a misspelled word, and you want to determine which word they intended.

The chapter compares `hish` with `fish` and `vista`.

### What Is a Substring?

A substring is a sequence of consecutive characters.

For example:
- `hish` and `fish` share `ish`, with a length of 3.
- `hish` and `vista` share `is`, with a length of 2.

Therefore, `fish` is the closer match.

### Building the Grid

For this problem:
- **Rows:** Characters of the first word.
- **Columns:** Characters of the second word.
- **Cells:** Length of the longest common substring ending at the corresponding character positions.

### Formula

If the characters match:

`cell[i][j] = cell[i-1][j-1] + 1`

If they do not match:

`cell[i][j] = 0`

A mismatch resets the current matching substring because a substring must contain consecutive characters.

### Finding the Answer

Unlike the Knapsack Problem, the final answer is not necessarily in the last cell.

The answer is the **largest value anywhere in the grid**.

---

## 6. Longest Common Subsequence

The chapter then introduces a related but different problem.

Consider comparing `fosh` with `fish` and `fort`.

The longest common substring gives both comparisons a length of 2, but `fosh` is closer to `fish`.

This leads to the Longest Common Subsequence problem.

### What Is a Subsequence?

A subsequence is a sequence of characters that appear in the same relative order, but they do not have to be consecutive.

### Building the Grid

The grid compares characters from the two words.

Each cell stores the length of the longest common subsequence for the corresponding prefixes.

### Formula

If the characters match:

`cell[i][j] = cell[i-1][j-1] + 1`

If they do not match:

`cell[i][j] = max(cell[i-1][j], cell[i][j-1])`

When characters do not match, the algorithm chooses the better result from:
- The cell above.
- The cell to the left.

> **Additional Note:** Unlike the substring grid, the answer here is always in the last cell (bottom-right), because each cell already accounts for the whole prefixes up to that point and values never decrease along a row or column.

### Applications

The chapter mentions several real-world uses:

- **Biology:** Comparing DNA sequences to identify similarities.
- **Diff tools:** Finding differences between files, such as `git diff`.
- **String similarity:** Levenshtein distance, used in spell-checking and other applications.

---

## 7. How to Approach a Dynamic Programming Problem

The chapter provides several practical guidelines:

1. Think about whether the problem involves optimizing something under a constraint.
2. Determine whether it can be divided into discrete subproblems.
3. Consider representing the problem as a grid.
4. Identify what each cell should store. Usually, it is the value you are trying to optimize.
5. Determine what the rows and columns represent.
6. Find a formula for calculating each cell using previously solved subproblems.

There is **no single formula** that works for every Dynamic Programming problem. The formula depends on the problem itself.

Sometimes you need to experiment with different ways of defining the subproblems before finding a working solution.

---

## 8. Chapter Recap

- Dynamic Programming is useful for optimization problems with constraints.
- A problem should be divisible into discrete subproblems.
- Dynamic Programming solutions in this chapter use a grid.
- Each cell represents a subproblem.
- Cell values usually represent what you are trying to optimize.
- Smaller subproblem solutions help calculate larger solutions.
- The correct grid structure and formula depend on the problem.
- There is no universal formula for Dynamic Programming.

---

## Key Concepts to Remember

| Concept | Meaning |
|---|---|
| Dynamic Programming | Solving a problem by building on smaller subproblems |
| Knapsack Problem | Maximizing value under a capacity constraint |
| Substring | Consecutive characters in a string |
| Subsequence | Characters in the same relative order, not necessarily consecutive |
| Longest Common Substring | Finding the longest consecutive sequence shared by two strings |
| Longest Common Subsequence | Finding the longest ordered sequence shared by two strings |
| DP Grid | A table in which each cell represents a subproblem |

---

## Chapter Exercises

- **11.1:** Decide whether to include an additional mechanical keyboard player in the knapsack.
- **11.2:** Find the optimal set of camping items for a 6 lb knapsack.
- **11.3:** Build and fill the grid for the Longest Common Substring of `blue` and `clues`.
