"""
Chapter 9 — Dijkstra's Algorithm
Grokking Algorithms — Second Edition

The Story:
You want to trade your items until you get a piano.
There are several possible trades, and each trade has a cost.

Your goal is to find the cheapest path from Start to Finish.

Dijkstra's algorithm helps you find the lowest-cost path
in a weighted graph, provided all edge weights are nonnegative.
"""

import math

# ============================================================
# 1. The Trade Network — Weighted Graph
# ============================================================

# Each node represents a place in our trading journey.
# Each edge represents a possible trade.
# The number represents the cost of that trade.

graph = {
    "Start": {
        "A": 6,
        "B": 2,
    },
    "A": {
        "Finish": 1,
    },
    "B": {
        "A": 3,
        "Finish": 5,
    },
    "Finish": {},
}


# ============================================================
# 2. The Costs Table
# ============================================================

# costs[node] stores the cheapest known cost
# from Start to that node.

infinity = math.inf

costs = {
    "A": 6,
    "B": 2,
    "Finish": infinity,
}


# ============================================================
# 3. The Parents Table
# ============================================================

# parents[node] stores the previous node
# on the currently cheapest known path.
parents = {
    "Start": None,
    "A": "Start",
    "B": "Start",
    "Finish": None,
}

# ============================================================
# 4. The Processed Set
# ============================================================

# Once a node is processed, we don't process it again.
# Dijkstra's algorithm assumes its cheapest path is finalized.

processed = set()


# ============================================================
# 5. Find the Cheapest Unprocessed Node
# ============================================================


def find_lowest_cost_node(costs):
    """
    Return the unprocessed node with the lowest known cost.

    This implementation scans the costs dictionary.
    A priority queue can make this operation more efficient.
    """

    lowest_cost = math.inf
    lowest_cost_node = None

    for node, cost in costs.items():
        if cost < lowest_cost and node not in processed:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node


# ============================================================
# 6. Run Dijkstra's Algorithm
# ============================================================

print("Starting the trading journey...\n")

node = find_lowest_cost_node(costs)

while node is not None:
    # Get the cheapest known cost to reach this node.
    cost = costs[node]

    # Get all outgoing neighbors and their edge weights.
    neighbors = graph[node]

    print(f"Processing: {node}")
    print(f"Current cost: {cost}")

    for neighbor, edge_weight in neighbors.items():
        # Calculate the cost of reaching the neighbor
        # through the current node.
        new_cost = cost + edge_weight

        # Is this route cheaper than the previously known route?
        if costs[neighbor] > new_cost:
            # Update the cheapest known cost.
            costs[neighbor] = new_cost

            # Record the new parent.
            parents[neighbor] = node

            print(f"  Better route found to {neighbor}: {new_cost}")

    # This node is now processed.
    processed.add(node)

    print()

    # Find the next cheapest unprocessed node.
    node = find_lowest_cost_node(costs)


# ============================================================
# 7. Display the Final Costs
# ============================================================

print("Final costs:")

for node, cost in costs.items():
    print(f"{node}: {cost}")


# ============================================================
# 8. Reconstruct the Cheapest Path
# ============================================================

# The parents table lets us trace the path backward
# from Finish to Start.

path = []
current_node = "Finish"

while current_node is not None:
    path.append(current_node)
    current_node = parents[current_node]

# Reverse the path to display it from Start to Finish.
path.reverse()


# ============================================================
# 9. The Final Result
# ============================================================

print("\nCheapest path:")
print(" -> ".join(path))

print(f"Total cost: {costs['Finish']}")

## Expected Output

"""
Starting the trading journey...

Processing: B
Current cost: 2
  Better route found to A: 5
  Better route found to Finish: 7

Processing: A
Current cost: 5
  Better route found to Finish: 6

Processing: Finish
Current cost: 6

Final costs:
A: 5
B: 2
Finish: 6

Cheapest path:
Start -> B -> A -> Finish
Total cost: 6


## Important Notes

- **Weighted Graph:** Each edge has a cost.
- **Dijkstra:** Finds the minimum total cost, not necessarily the path with the fewest edges.
- **Greedy Choice:** Processes the unprocessed node with the lowest known cost.
- **Relaxation:** Updates a neighbor's cost when a cheaper route is found.
- **Parents:** Keeps track of the path.
- **Processed:** Prevents processing a node more than once.
- **Negative Weights:** Dijkstra does not work correctly with negative-weight edges. Bellman–Ford is an alternative.
- **Efficiency:** This implementation scans the costs dictionary to find the cheapest node. A Priority Queue built on a Heap can improve efficiency.

**Remember:** Dijkstra's algorithm requires all edge weights to be nonnegative. Graphs may contain cycles as long as this condition holds.

"""
