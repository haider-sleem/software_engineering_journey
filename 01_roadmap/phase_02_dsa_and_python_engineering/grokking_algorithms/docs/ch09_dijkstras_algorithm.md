# Chapter 9 — Dijkstra’s Algorithm
**Grokking Algorithms — 2nd Edition**

## 1. Shortest Paths: BFS vs. Dijkstra

There are different meanings of a shortest path:

- **Unweighted Graph:** The shortest path is the path with the fewest edges (segments).
- **Weighted Graph:** The shortest path is the path with the smallest total edge weight.

Use:

- **Breadth-First Search (BFS):** To find the shortest path in an unweighted graph.
- **Dijkstra’s Algorithm:** To find the shortest path in a weighted graph with nonnegative edge weights.

A path with fewer edges is not necessarily the fastest or cheapest path.

## 2. Weighted Graphs

- A **weight** is a number assigned to an edge.
- A **weighted graph** is a graph whose edges have weights.
- An **unweighted graph** is a graph without edge weights.

Weights can represent different things, such as:

- Travel time.
- Distance.
- Financial cost.
- Any quantity we want to minimize.

Dijkstra's algorithm finds the path with the smallest total weight, not necessarily the path with the fewest edges.

## 3. Dijkstra’s Algorithm

Dijkstra's algorithm finds the minimum-cost path from a starting node to other nodes in a weighted graph.

### The Four Steps

1. **Find the cheapest unprocessed node.**
   - Choose the node with the smallest known cost from the start.

2. **Update the costs of its neighbors.**
   - Calculate the cost of reaching each neighbor through the current node.
   - If this new path is cheaper, update the neighbor's cost and parent.

3. **Mark the current node as processed and repeat.**
   - Continue until there are no unprocessed nodes left to examine.

4. **Calculate the final path.**
   - Follow the parent references backward from the destination to reconstruct the path.

### The Core Idea

When Dijkstra selects the cheapest unprocessed node, its current cost is already optimal, provided all edge weights are nonnegative.

There cannot be a cheaper path to that node through another unprocessed node, because reaching that other node already costs at least as much.

This is why a processed node does not need to be processed again.

## 4. Cost and Parent Tables

Dijkstra's implementation uses three hash tables and one set.

### 4.1 Graph

Stores each node's outgoing neighbors and the weight of each edge.

Example:

```python
graph = {
    "start": {
        "a": 6,
        "b": 2
    },
    "a": {
        "fin": 1
    },
    "b": {
        "a": 3,
        "fin": 5
    },
    "fin": {}
}
```

- `graph["start"]` contains Start's outgoing neighbors.
- `graph["start"]["a"]` gives the weight of the edge from Start to A.
- An empty dictionary means the node has no outgoing neighbors.

### 4.2 Costs

Stores the current cheapest known cost from the starting node to each node.

```python
import math

infinity = math.inf

costs = {
    "a": 6,
    "b": 2,
    "fin": infinity
}
```

- Initially, direct neighbors have their edge weights as costs.
- Nodes with no known path initially receive infinity.
- Costs are updated whenever a cheaper path is discovered.

### 4.3 Parents

Stores the previous node on the currently cheapest known path.

```python
parents = {
    "a": "start",
    "b": "start",
    "fin": None
}
```

When a cheaper path to a node is found, its parent is updated to the node through which that cheaper path was discovered.

The parent table is used to reconstruct the final path.

### 4.4 Processed Set

Stores nodes that have already been processed.

```python
processed = set()
```

A processed node does not need to be processed again when all edge weights are nonnegative.

## 5. Relaxation: Updating Neighbor Costs

For each outgoing neighbor:

```python
new_cost = cost + edge_weight

if costs[neighbor] > new_cost:
    costs[neighbor] = new_cost
    parents[neighbor] = current_node
```

This operation is commonly called **relaxation**.

It compares:

- The currently known cost to the neighbor.
- The cost of reaching the neighbor through the current node.

If the new route is cheaper:

1. Update the neighbor's cost.
2. Update its parent.

Otherwise, keep the existing values.

## 6. Reconstructing the Shortest Path

Dijkstra's algorithm maintains the cheapest costs and their corresponding parents.

To find the actual path:

1. Start at the destination.
2. Look up its parent.
3. Continue following parents backward.
4. Stop when you reach the starting node.
5. Reverse the collected sequence.

The cost table tells you the minimum total cost; the parent table tells you which nodes form the path.

The shortest-path problem is not limited to physical distance. It can also mean minimizing money, time, or another measurable cost.

## 7. Negative-Weight Edges

A **negative-weight edge** has a weight below zero.

For example, a weight of `-7` means that taking the edge reduces the total cost by 7.

### Why Dijkstra Fails with Negative Weights

Dijkstra assumes that once a node is selected as the cheapest unprocessed node, its cost cannot be improved.

Negative-weight edges break this assumption.

A later path may reach an already processed node with a lower cost. Dijkstra will not correctly reconsider that node and its outgoing edges.

Therefore:

- Dijkstra works with nonnegative edge weights.
- Dijkstra does not work correctly with negative-weight edges.
- **Bellman–Ford** is an alternative for shortest paths when negative-weight edges are present.

Bellman–Ford is mentioned but not implemented in this chapter.

## 8. Cycles

A **cycle** is a path that starts at a node and eventually returns to the same node.

With nonnegative edge weights, going around a cycle cannot make a path cheaper because it only adds weight.

**Important clarification:** The book describes Dijkstra as working on graphs without cycles and with nonnegative weights. More precisely, the essential restriction is that edge weights must be nonnegative. Dijkstra can also work on graphs containing cycles, as long as all edge weights are nonnegative.

An undirected edge can be represented as two directed edges, one in each direction. This creates a cycle of length two, but it does not prevent Dijkstra from working.

## 9. Dijkstra’s Implementation

The book's implementation uses:

- A graph represented by nested dictionaries.
- A `costs` dictionary.
- A `parents` dictionary.
- A `processed` set.
- A helper function called `find_lowest_cost_node()`.

### Main Algorithm

```python
node = find_lowest_cost_node(costs)

while node is not None:
    cost = costs[node]
    neighbors = graph[node]

    for neighbor in neighbors:
        new_cost = cost + neighbors[neighbor]

        if costs[neighbor] > new_cost:
            costs[neighbor] = new_cost
            parents[neighbor] = node

    processed.add(node)
    node = find_lowest_cost_node(costs)
```

### Finding the Lowest-Cost Node

```python
def find_lowest_cost_node(costs):
    lowest_cost = math.inf
    lowest_cost_node = None

    for node in costs:
        cost = costs[node]

        if cost < lowest_cost and node not in processed:
            lowest_cost = cost
            lowest_cost_node = node

    return lowest_cost_node
```

The function:

1. Iterates over all nodes in the cost table.
2. Ignores already processed nodes.
3. Finds the node with the smallest known cost.
4. Returns that node, or `None` when no unprocessed node remains.

The main loop ends when all reachable nodes with finite costs have been processed.

**Implementation note:** The book's example assumes the graph and cost table are prepared consistently. A general-purpose implementation should also handle unreachable nodes and ensure that every referenced neighbor has an initial cost.

## 10. Improving Performance: Priority Queue and Heap

The book's implementation searches through the entire cost table every time it needs the cheapest unprocessed node.

This is straightforward but can be inefficient.

A more efficient implementation can use:

- A **Priority Queue** to retrieve the lowest-cost node.
- A **Heap** as the underlying data structure for the priority queue.

The book mentions this optimization but does not implement it in this chapter.

## 11. Key Takeaways

- BFS finds shortest paths in unweighted graphs.
- Dijkstra finds minimum-cost paths in weighted graphs with nonnegative edge weights.
- A path's cost is the sum of its edge weights.
- Dijkstra repeatedly selects the cheapest unprocessed node.
- Neighbor costs are updated when a cheaper route is found.
- The `costs` table stores the best known costs.
- The `parents` table stores the path information.
- The `processed` set prevents processing a node more than once.
- Negative-weight edges invalidate Dijkstra's greedy assumption.
- Bellman–Ford is an alternative when negative-weight edges exist.
- A priority queue implemented with a heap can improve the efficiency of finding the next cheapest node.

## 12. What to Understand and Practice

You should be able to:

1. Explain the difference between BFS and Dijkstra.
2. Identify a weighted graph and interpret its edge weights.
3. Trace Dijkstra's four steps manually.
4. Update costs and parents when a cheaper path is found.
5. Explain why the cheapest unprocessed node can be finalized.
6. Reconstruct a shortest path using the parent table.
7. Explain why negative-weight edges break Dijkstra.
8. Implement the basic version using dictionaries and a processed set.
9. Explain why a priority queue and heap can improve the implementation.

**Chapter scope:** The chapter teaches the basic Dijkstra implementation using a linear search for the cheapest node. The priority-queue optimization and Bellman–Ford are introduced but not implemented.
