# Chapter 10 — Greedy Algorithms

> *Grokking Algorithms, 2nd Edition — Aditya Bhargava*

## 1. Overview

A **Greedy Algorithm** is a simple problem-solving strategy.

At each step, it chooses the locally optimal option, hoping to reach a globally optimal solution.

### Key Characteristics

- Makes the best-looking choice at each step.
- Makes decisions one at a time.
- Does not generally reconsider previous decisions.
- Is usually simple to implement and fast to execute.
- Does not guarantee an optimal solution for every problem.

The chapter explores three problems to demonstrate where greedy algorithms work, where they fail, and where they are useful as approximation algorithms.

---

## 2. The Classroom Scheduling Problem

### Problem

You have one classroom and a list of classes with different starting and ending times.

Some classes overlap, so you cannot hold all of them.

**Goal:** Select the maximum number of non-overlapping classes.

### Greedy Strategy

1. Pick the class that ends the earliest.
2. Pick the next class that starts after the previous class ends and has the earliest ending time.
3. Repeat until no more compatible classes can be selected.

### Result

In the book's example, the selected classes are:

- Art
- Math
- Music

The algorithm selects three non-overlapping classes.

### Important Concept

This greedy strategy produces the **optimal solution** for this scheduling problem.

At every step, choosing the class that finishes earliest leaves as much time as possible for the remaining classes.

This strategy fits this specific goal (maximizing the number of non-overlapping classes); it is not a general rule for every scheduling problem.

**Key Takeaway:** A greedy algorithm can produce a globally optimal solution when the problem has the right properties.

---

## 3. The Knapsack Problem

### Problem

You are a thief with a knapsack that can hold up to 35 pounds.

You have several items, each with a different weight and value.

**Goal:** Maximize the total value of the items without exceeding the weight limit.

### Greedy Strategy

1. Pick the most expensive item that fits.
2. Pick the next most expensive item that still fits.
3. Continue until no more items can be added.

### Why It Fails

In the book's example:

- The stereo system is the most expensive item.
- Choosing it fills the knapsack.
- Its total value is $3,000.

However, choosing the laptop and guitar instead gives a total value of $3,500.

Therefore, the greedy strategy does not produce the optimal solution.

### Important Concept

A locally optimal choice does not necessarily lead to a globally optimal solution.

Sometimes, a good approximate solution is sufficient. Greedy algorithms are useful because they are simple to implement and often produce good results.

For the knapsack example specifically, the greedy strategy gives no guarantee of a good approximation: it can give poor results, and the book does not provide a mathematical guarantee here.

The book revisits the Knapsack Problem in Chapter 11 using Dynamic Programming.

---

## 4. The Set-Covering Problem

### Problem

You want to broadcast a radio show across all 50 US states.

You have several radio stations, and each station covers a specific group of states.

**Goal:** Find the smallest collection of stations that covers all 50 states.

### Exact Solution

One possible approach is to:

1. Generate every possible subset of stations.
2. Check which subsets cover all 50 states.
3. Select the subset with the fewest stations.

The collection of all possible subsets is called the **Power Set**.

For `n` stations, there are:

`2^n` possible subsets.

Therefore, the exact approach takes **O(2^n)** time.

This becomes extremely slow as the number of stations increases.

The book explains that there is no known fast algorithm for finding the exact solution to this problem.

### Greedy Approximation Strategy

Instead of checking every possible subset:

1. Pick the station that covers the largest number of currently uncovered states.
2. Add that station to the final selection.
3. Remove its covered states from the states still needed.
4. Repeat until all states are covered.

A selected station may also cover states that were already covered.

### Important Concept: Approximation Algorithms

An **Approximation Algorithm** finds a good solution when calculating the exact optimal solution takes too much time.

Approximation algorithms are evaluated based on:

- **Speed:** How quickly they produce a solution.
- **Accuracy:** How close the solution is to the optimal solution.

For the Set-Covering Problem, the greedy algorithm runs in **O(n²)** time, where `n` is the number of radio stations. This is the simplified figure the book gives for this chapter's implementation; the cost of each set operation also depends on the number of states.

It does not guarantee the minimum possible number of stations, but it produces a solution much faster than checking every possible subset.

---

## 5. Implementing Set-Covering in Python

The book demonstrates how to implement the greedy Set-Covering algorithm using Python sets and dictionaries.

### 5.1 Representing the Data

First, define the states that need coverage:

```python
states_needed = set([
    "mt", "wa", "or", "id",
    "nv", "ut", "ca", "az"
])
```

A `set` stores unique elements and automatically prevents duplicates.

Next, define the available stations:

```python
stations = {}

stations["kone"] = set(["id", "nv", "ut"])
stations["ktwo"] = set(["wa", "id", "mt"])
stations["kthree"] = set(["or", "nv", "ca"])
stations["kfour"] = set(["nv", "ut"])
stations["kfive"] = set(["ca", "az"])
```

- Dictionary keys represent station names.
- Dictionary values represent the states covered by each station.

Finally, create a set to store the selected stations:

```python
final_stations = set()
```

### 5.2 Finding the Best Station

For each iteration, the algorithm searches for the station that covers the largest number of uncovered states.

```python
best_station = None
states_covered = set()

for station, states_for_station in stations.items():
    covered = states_needed & states_for_station

    if len(covered) > len(states_covered):
        best_station = station
        states_covered = covered
```

The expression:

```python
covered = states_needed & states_for_station
```

uses **Set Intersection** to find the states that are both:

- Still needed.
- Covered by the current station.

The algorithm then compares the number of newly covered states with the best result found so far.

### 5.3 Updating the Result

After selecting the best station:

```python
final_stations.add(best_station)
states_needed -= states_covered
```

- Add the selected station to `final_stations`.
- Remove its newly covered states from `states_needed`.

Repeat until `states_needed` becomes empty.

### 5.4 Complete Greedy Loop

```python
while states_needed:
    best_station = None
    states_covered = set()

    for station, states in stations.items():
        covered = states_needed & states

        if len(covered) > len(states_covered):
            best_station = station
            states_covered = covered

    states_needed -= states_covered
    final_stations.add(best_station)
```

The book's example produces:

```python
{
    "ktwo",
    "kthree",
    "kone",
    "kfive"
}
```

Another valid solution is:

```python
{
    "ktwo",
    "kthree",
    "kfour",
    "kfive"
}
```

This demonstrates that ties between stations (here `kone` and `kfour` both cover `ut`) can lead to different valid solutions. Because the station comparison uses a strict `>`, on a tie the loop keeps the station it found first, so the result depends on the order in which the stations are scanned. Both contain four stations, which is the minimum for this example; in general, the greedy result is not guaranteed to be the smallest possible collection.

### Additional Note: When the Loop Cannot Finish

> *Beyond the book's explanation; included for completeness.*

The loop assumes every needed state is covered by at least one station. If some state is covered by no station, `states_covered` stays empty, `states_needed` never shrinks, and the loop never ends.

A guarded version raises an error instead, and works on a copy so the original set is not emptied by `-=`:

```python
remaining_states = states_needed.copy()
final_stations = set()

while remaining_states:
    best_station = None
    states_covered = set()

    for station, states in stations.items():
        covered = remaining_states & states

        if len(covered) > len(states_covered):
            best_station = station
            states_covered = covered

    if best_station is None:
        raise ValueError("Some states cannot be covered")

    remaining_states -= states_covered
    final_stations.add(best_station)
```

---

## 6. Python Set Operations

The Set-Covering implementation relies on several set operations.

### Set Union (`|`)

Combines elements from both sets without duplicates.

```python
fruits | vegetables
```

### Set Intersection (`&`)

Returns elements that exist in both sets.

```python
fruits & vegetables
```

### Set Difference (`-`)

Returns elements that exist in the first set but not in the second.

```python
fruits - vegetables
```

### Removing Elements with Difference Assignment (`-=`)

Updates the original set by removing elements found in another set.

```python
states_needed -= states_covered
```

### Important Set Properties

- Sets contain unique elements.
- Sets do not preserve duplicate values.
- Set operations make it easier to compare and manipulate collections of unique elements.

---

## 7. NP-Hard Problems

The Set-Covering Problem is an example of an **NP-hard problem**.

In this chapter, the important idea is that finding an exact optimal solution can require an impractical amount of time as the input grows.

For such problems, an approximation algorithm can be a practical alternative.

Greedy algorithms are useful because they are:

- Easy to design.
- Relatively simple to implement.
- Often fast.
- Capable of producing good approximate solutions.

### Additional Note: NP, NP-hard and NP-complete

> *Beyond the book's explanation; included for completeness.*

- **NP:** problems where a proposed solution can be verified in polynomial time.
- **NP-hard:** problems at least as hard as the hardest problems in NP.
- **NP-complete:** problems that are both in NP and NP-hard.

The decision version of set covering ("is there a cover with at most k stations?") is NP-complete; the optimization version in this chapter ("find the smallest cover") is NP-hard.

---

## 8. Key Takeaways

1. Greedy algorithms make locally optimal choices, hoping to reach a globally optimal solution.
2. A greedy strategy can produce an optimal solution for some problems, such as the Classroom Scheduling Problem.
3. A greedy strategy can fail to produce an optimal solution, as demonstrated by the Knapsack Problem.
4. The Set-Covering Problem illustrates why approximation algorithms are useful.
5. The Power Set contains all possible subsets of a set and has `2^n` subsets.
6. Approximation algorithms are evaluated by their speed and how close their results are to the optimal solution.
7. Python sets provide useful operations such as union, intersection, and difference.
8. Greedy algorithms are particularly useful when an exact solution is too expensive to compute.

## 9. Practice Exercises from the Chapter

### Exercise 10.1 — Truck Packing

A furniture company needs to pack boxes of different sizes into trucks.

- Design a greedy strategy to maximize the space used in each truck.
- Determine whether your strategy guarantees an optimal solution.

**Book's strategy:** Pick the largest box that will fit in the remaining space, and repeat until you can't pack any more boxes.

**Does it guarantee an optimal solution?** No. *(Example of mine, not from the book: with a truck of 10 units and boxes of 6, 5 and 5, the strategy packs the 6 and nothing else fits, using 6 units, while the two 5s fill the truck.)*

### Exercise 10.2 — Planning a Trip

You have seven days to visit places in Europe.

Each place has:
- A point value representing how much you want to visit it.
- An estimated visit duration.

Design a greedy strategy to maximize the total points within seven days.

Determine whether your strategy guarantees an optimal solution.

**Book's strategy:** Keep picking the activity with the highest point value that you can still do in the time you have left.

**Does it guarantee an optimal solution?** No. Picking a high-point activity can use up the time you need for other activities whose total points are higher. *(Example of mine, not from the book: with 7 days and activities worth 10 points for 5 days, 8 points for 4 days and 7 points for 3 days, the strategy takes the first and nothing else fits, giving 10 points, while the other two together give 15.)*

---

**Final Reminder:** Greedy is a problem-solving strategy, not a single algorithm. Its success depends on the specific problem and whether local choices can lead to a globally optimal solution.
