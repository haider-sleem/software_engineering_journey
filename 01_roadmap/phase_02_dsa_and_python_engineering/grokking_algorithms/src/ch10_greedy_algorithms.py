"""
Chapter 10 — Greedy Algorithms
Book: Grokking Algorithms, 2nd Edition
Author: Aditya Bhargava

A story-driven implementation of the chapter's main ideas.

The story follows three problems:

1. Classroom Scheduling
2. The Knapsack Problem
3. The Set-Covering Problem

The goal is to understand how a greedy strategy works,
when it produces an optimal solution, and when it does not.
"""


# ============================================================
# 1. THE STORY BEGINS: WHAT IS A GREEDY ALGORITHM?
# ============================================================

"""
Imagine that you have a problem and several possible choices.

Instead of examining every possible combination, you make
the best-looking choice at the current step.

Then you repeat the process.

This is the idea behind a Greedy Algorithm.

At each step:
    1. Examine the available choices.
    2. Select the locally optimal choice.
    3. Continue with the remaining problem.

Two important terms:

- Locally Optimal:
  The best choice at the current step.

- Globally Optimal:
  The best possible solution to the entire problem.

The important question is:

Does choosing the locally optimal option at every step
lead to the globally optimal solution?

Sometimes yes, sometimes no.

Let's meet our first problem.
"""


# ============================================================
# 2. STORY ONE: THE CLASSROOM SCHEDULING PROBLEM
# ============================================================

"""
You manage a classroom.

Several classes want to use the same room, but some classes
overlap in time.

You cannot hold two overlapping classes.

Your goal is to schedule as many classes as possible.

A greedy strategy:

    Pick the class that finishes earliest.

Then:

    Pick the next class that starts at or after the moment the previous
    class finishes, choosing the earliest-finishing compatible class.

Repeat until no more classes can be scheduled.

Why choose the earliest-finishing class?

Because it leaves as much time as possible for the remaining
classes.

For this particular problem, this greedy strategy produces
an optimal solution.

The following schedule is illustrative and demonstrates
the selection rule from the book.
"""


def schedule_classes(classes):
    """
    Select the maximum number of non-overlapping classes
    using the earliest-finish-time greedy strategy.

    Each class is represented as:
        (class_name, start_time, end_time)

    Times are represented as integers for simplicity.
    """

    # Sort classes by their ending time.
    classes = sorted(classes, key=lambda class_info: class_info[2])

    selected_classes = []
    last_end_time = None

    for class_name, start_time, end_time in classes:
        # The first class can always be selected.
        # Every following class must start at or after the moment the
        # previous selected class has finished (hence >=).
        if last_end_time is None or start_time >= last_end_time:
            selected_classes.append(class_name)
            last_end_time = end_time

    return selected_classes


classes = [
    ("Art", 9, 10),
    ("English", 9, 11),
    ("Math", 10, 12),
    ("CS", 11, 13),
    ("Music", 12, 14),
]

selected = schedule_classes(classes)

print("Selected classes:", selected)

# Expected:
# ['Art', 'Math', 'Music']


"""
What did we learn?

The algorithm did not examine every possible combination
of classes.

It simply selected the class that finished earliest,
then repeated the same rule.

For this problem, the local choices lead to the global optimum.

But do not assume that every greedy strategy works.
Our next story demonstrates exactly that.
"""


# ============================================================
# 3. STORY TWO: THE KNAPSACK PROBLEM
# ============================================================

"""
Imagine that you are a thief.

You have a knapsack that can carry at most 35 pounds.

You are looking at several valuable items.

Your goal is to maximize the total value of the items
you put into the knapsack without exceeding its capacity.

A simple greedy strategy:

    1. Pick the most expensive item that fits.
    2. Pick the next most expensive item that still fits.
    3. Continue until no remaining item can fit.

Sounds reasonable.

But this time, the strategy fails.

The book's example gives these values:

    Stereo system: $3,000
    Laptop + Guitar: $3,500

The stereo is the most expensive individual item.
However, choosing the laptop and guitar gives a higher
combined value.

The following weights are illustrative, chosen to demonstrate
the book's example with a 35-pound capacity.
"""


def greedy_knapsack(items, capacity):
    """
    Apply a greedy strategy:

    Always choose the most valuable remaining item that fits.

    Each item is represented as:
        (item_name, weight, value)

    This is a greedy heuristic, not a guaranteed optimal
    solution to the general 0/1 Knapsack Problem.
    """

    # Consider the most valuable items first.
    items = sorted(items, key=lambda item: item[2], reverse=True)

    selected_items = []
    total_weight = 0
    total_value = 0

    for item_name, weight, value in items:
        # Skip an item if it does not fit.
        if total_weight + weight <= capacity:
            selected_items.append(item_name)
            total_weight += weight
            total_value += value

    return selected_items, total_weight, total_value


items = [
    ("Stereo", 35, 3000),
    ("Laptop", 20, 2000),
    ("Guitar", 15, 1500),
]

selected_items, total_weight, total_value = greedy_knapsack(items, capacity=35)

print("\nGreedy Knapsack:")
print("Selected:", selected_items)
print("Total weight:", total_weight)
print("Total value:", total_value)

# Greedy result:
# Selected: ['Stereo']
# Total weight: 35
# Total value: 3000

# A better combination:
# Laptop + Guitar
# Total weight: 35
# Total value: 3500


"""
What went wrong?

The algorithm selected the most valuable individual item.

But it did not consider whether a combination of other items
would produce a greater total value.

This demonstrates an important distinction:

    Locally optimal choice != Always globally optimal solution

The greedy strategy is not guaranteed to solve every problem
optimally.

However, sometimes a good approximate answer is sufficient.

That brings us to the third story.
"""


# ============================================================
# 4. STORY THREE: THE SET-COVERING PROBLEM
# ============================================================

"""
Imagine that you are starting a radio show.

You want listeners in all 50 US states.

You have several radio stations, and each station covers
a specific group of states.

Each station costs money.

Your goal is to select the smallest possible number of stations
that together cover every required state.

This is the Set-Covering Problem.

First, consider the exact approach.

You could:

    1. Generate every possible subset of stations.
    2. Check which subsets cover all required states.
    3. Choose the subset containing the fewest stations.

The collection of all possible subsets is called the Power Set.

If there are n stations, the Power Set contains:

    2^n subsets

Therefore, the exact approach takes O(2^n) time.

This becomes extremely expensive as the number of stations grows.

The book identifies Set-Covering as an NP-hard problem.

NP-hard does not mean that finding a solution is impossible.
It means that finding the exact optimal solution can be
computationally impractical as the input grows.

So, instead of searching for the exact solution,
we will use a Greedy Approximation Algorithm.
"""


# ============================================================
# 5. UNDERSTANDING PYTHON SETS
# ============================================================

"""
Before solving Set-Covering, we need to understand sets.

A set is a collection of unique elements.

Unlike a list, a set does not contain duplicate elements.

Example:
"""


numbers = [1, 2, 2, 3, 3, 3]

unique_numbers = set(numbers)

print("\nUnique numbers:", unique_numbers)

# Possible output:
# {1, 2, 3}


"""
Python provides useful operations for working with sets.

1. Union (|)
   Combines elements from both sets.

2. Intersection (&)
   Returns elements that exist in both sets.

3. Difference (-)
   Returns elements that exist in the first set
   but not in the second.

4. Difference Assignment (-=)
   Removes elements from the original set.
"""


fruits = {"avocado", "tomato", "banana"}
vegetables = {"beets", "carrots", "tomato"}

# Union: combine both sets.
print("\nUnion:", fruits | vegetables)

# Intersection: common elements.
print("Intersection:", fruits & vegetables)

# Difference: elements in fruits but not vegetables.
print("Difference:", fruits - vegetables)


# ============================================================
# 6. PREPARING THE SET-COVERING PROBLEM
# ============================================================

"""
We will use a smaller example from the book.

Instead of all 50 states, we will cover these eight states:

    Montana, Washington, Oregon, Idaho,
    Nevada, Utah, California, Arizona

Each station covers a particular group of states.

We represent:

    states_needed:
        A set of states that still need coverage.

    stations:
        A dictionary where:
            key   = station name
            value = set of states covered by that station.

    final_stations:
        A set containing the stations we eventually select.
"""


states_needed = {"mt", "wa", "or", "id", "nv", "ut", "ca", "az"}

stations = {
    "kone": {"id", "nv", "ut"},
    "ktwo": {"wa", "id", "mt"},
    "kthree": {"or", "nv", "ca"},
    "kfour": {"nv", "ut"},
    "kfive": {"ca", "az"},
}

final_stations = set()


# ============================================================
# 7. THE GREEDY STRATEGY: FIND THE BEST STATION
# ============================================================

"""
Now the algorithm begins.

At every iteration, we examine every available station.

For each station, we ask:

    How many states does this station cover
    that are still uncovered?

The station covering the largest number of currently
uncovered states becomes our best_station.

Two variables are important:

    best_station:
        The name of the best station found so far.

    states_covered:
        The largest set of newly covered states found so far.

The expression:

    states_needed & states_for_station

uses set intersection.

It returns only the states that:
    - We still need.
    - The current station can cover.

We compare the size of this set with the current best result.
"""


best_station = None
states_covered = set()

for station, states_for_station in stations.items():
    covered = states_needed & states_for_station

    if len(covered) > len(states_covered):
        best_station = station
        states_covered = covered


print("\nBest station in the first iteration:", best_station)
print("Newly covered states:", states_covered)


# ============================================================
# 8. REPEATING THE PROCESS UNTIL ALL STATES ARE COVERED
# ============================================================

"""
Finding one good station is not enough.

We must repeat the process until states_needed is empty.

The complete greedy loop works as follows:

    1. Reset best_station and states_covered.
    2. Examine every station.
    3. Find the station covering the most uncovered states.
    4. Add that station to final_stations.
    5. Remove its newly covered states from states_needed.
    6. Repeat.

Notice this line:

    states_needed -= states_covered

It removes the states that have just been covered.

This ensures that the next iteration focuses only on
the states that remain uncovered.

The book's implementation assumes that the available stations
can cover all required states.

We add a safety check here: if no station can cover any
remaining state, stop instead of entering an infinite loop.
"""


def greedy_set_cover(states_needed, stations):
    """
    Find a collection of stations using the greedy
    Set-Covering approximation strategy.

    At each iteration, select the station that covers
    the largest number of currently uncovered states.

    Returns:
        A set of selected station names.

    Raises:
        ValueError if the available stations cannot cover
        all required states.
    """

    states_needed = set(states_needed)
    final_stations = set()

    while states_needed:
        best_station = None
        states_covered = set()

        # Examine every available station.
        for station, states_for_station in stations.items():
            # Find the states this station can newly cover.
            covered = states_needed & states_for_station

            # Keep the station that covers the most new states.
            if len(covered) > len(states_covered):
                best_station = station
                states_covered = covered

        # Safety check added to prevent an infinite loop
        # when no available station covers the remaining states.
        if best_station is None:
            raise ValueError("Some required states cannot be covered.")

        # Select the best station.
        final_stations.add(best_station)

        # Remove the states that are now covered.
        states_needed -= states_covered

    return final_stations


result = greedy_set_cover(states_needed, stations)

print("\nSelected stations:", result)

# One valid result is:
# {'kone', 'ktwo', 'kthree', 'kfive'}
#
# Another valid result is:
# {'ktwo', 'kthree', 'kfour', 'kfive'}


"""
Why can there be more than one valid result?

Different stations may cover the same number of uncovered states.

The algorithm keeps the first station it encounters when
there is a tie because it uses the strict comparison:

    len(covered) > len(states_covered)

Therefore, the order of stations can affect which valid
greedy solution is selected.

The important requirement is that all required states
must be covered.

Both results above use four stations, which is the minimum
for this example. In general, the greedy result is not
guaranteed to use the minimum possible number of stations.
"""


# ============================================================
# 9. APPROXIMATION ALGORITHMS
# ============================================================

"""
The Set-Covering Problem demonstrates the value of
Approximation Algorithms.

An Approximation Algorithm is useful when finding the exact
optimal solution takes too much time.

Instead of spending an impractical amount of time searching
for the perfect answer, we accept a solution that is close
to the optimum.

Approximation algorithms are evaluated by two main criteria:

1. Speed:
   How quickly can the algorithm produce a solution?

2. Accuracy:
   How close is the solution to the optimal answer?

Greedy algorithms are often useful for approximation because
they are simple to design and usually fast to execute.

For the Set-Covering example, the book gives the greedy
algorithm's time complexity as:

    O(n^2)

where n is the number of radio stations.

This is the book's simplified figure; the cost of each set
operation also depends on the number of states.

The exact Power Set approach takes:

    O(2^n)

The difference becomes significant as the number of stations
increases.
"""


# ============================================================
# 10. CHAPTER SUMMARY
# ============================================================

"""
The chapter teaches one central idea:

    Greedy algorithms optimize locally, hoping to reach
    a globally optimal solution.

The three examples demonstrate three different outcomes.

1. Classroom Scheduling
   The greedy strategy chooses the earliest-finishing
   compatible class.

   Result:
       It produces an optimal solution for this problem.

2. Knapsack Problem
   The greedy strategy chooses the most expensive item
   that fits.

   Result:
       It does not always produce an optimal solution.

3. Set-Covering Problem
   The greedy strategy chooses the station covering
   the most currently uncovered states.

   Result:
       It produces an approximate solution quickly,
       but does not guarantee the optimal solution.

Important terminology:

- Greedy Algorithm
- Local Optimum
- Global Optimum
- Power Set
- Approximation Algorithm
- NP-hard Problem

Important Python concepts:

- set()
- Set Union: |
- Set Intersection: &
- Set Difference: -
- Difference Assignment: -=
- Dictionary iteration: .items()

Final lesson:

Greedy algorithms are easy to write and often fast.

But before using a greedy strategy, you must understand
whether its local choices are guaranteed to lead to
the result your problem requires.
"""


# ============================================================
# 11. CHAPTER EXERCISES
# ============================================================

"""
Exercise 10.1 — Truck Packing

A furniture company needs to pack boxes of different sizes
into trucks.

Goal:
    Maximize the space used in each truck.

Tasks:
    1. Propose a greedy strategy.
    2. Explain the local choice at each step.
    3. Determine whether it guarantees an optimal solution.

Exercise 10.2 — Planning a Trip

You have seven days to visit places in Europe.

Each place has:
    - A point value representing how much you want to visit it.
    - An estimated visit duration.

Goal:
    Maximize the total points within seven days.

Tasks:
    1. Propose a greedy strategy.
    2. Explain the local choice at each step.
    3. Determine whether it guarantees an optimal solution.

Do not assume that a greedy strategy is optimal just
because it makes the best-looking choice at every step.
"""
