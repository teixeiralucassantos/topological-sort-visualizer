"""A topological sort tool - built from scratch - orders a directed
graph's nodes so every edge points from an earlier node to a later
one, using Kahn's algorithm, and also groups nodes into layers for
visualization: each layer is every node that becomes ready to
process at the same point in the algorithm.

## Why nodes with in-degree zero are the only ones ever safe to
place next

A node with any remaining incoming edge still has a prerequisite
that hasn't been placed yet - placing it anyway would put it before
something that must come first, breaking the ordering guarantee.
Kahn's algorithm only ever adds a node to the result once its
in-degree has dropped to zero, which is exactly the condition "every
prerequisite of this node has already been placed."

## Why removing a node's outgoing edges can make its neighbors
newly ready

A neighbor might have had several prerequisites, only one of which
was the node just placed - `topological_sort` decrements every
neighbor's in-degree count when a node is processed, and only
enqueues a neighbor once that count reaches zero, meaning its very
last remaining prerequisite has just been satisfied.

## Why a cycle is detected by comparing the final order's length to
the graph's node count, not by any special-case search

If the graph contains a cycle, every node in that cycle keeps at
least one incoming edge forever, since each depends on another
node in the same cycle that can never reach in-degree zero first -
so Kahn's algorithm simply runs out of ready nodes before placing
everyone. Checking whether the final order's length matches the
total node count is a direct, reliable sign a cycle exists,
without needing a separate depth-first cycle-detection pass.

## Why layering groups nodes by "round," not by longest-path depth

Visualizing a dependency graph usually means showing "everything
that can start right away" together, then "everything that becomes
unblocked next," and so on - which is exactly what processing
Kahn's algorithm in batches rather than one node at a time gives:
every node ready at the start of a given pass belongs to that
pass's layer, together, regardless of how many total steps away
from the graph's deepest root they individually are.
"""

from __future__ import annotations

from collections import deque

__all__ = ["topological_sort", "layers"]


def _in_degrees(graph):
    in_degree = {node: 0 for node in graph}
    for node in graph:
        for neighbor in graph[node]:
            in_degree[neighbor] = in_degree.get(neighbor, 0) + 1
            if neighbor not in graph:
                graph[neighbor] = []
    return in_degree


def topological_sort(graph):
    """Returns `(order, has_cycle)` for a directed graph given as
    `{node: [neighbors]}`. `order` lists nodes such that every edge
    points from an earlier node to a later one; `has_cycle` is True
    if no valid full ordering exists."""
    graph = {node: list(neighbors) for node, neighbors in graph.items()}
    in_degree = _in_degrees(graph)

    queue = deque(sorted(node for node, degree in in_degree.items() if degree == 0))
    order = []

    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in sorted(graph[node]):
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)

    has_cycle = len(order) != len(in_degree)
    return order, has_cycle


def layers(graph):
    """Returns a list of layers (each a list of nodes), where
    layer `i` contains every node that becomes ready to process
    only once all nodes in layers `0..i-1` have been placed.
    Returns `None` if the graph contains a cycle."""
    graph = {node: list(neighbors) for node, neighbors in graph.items()}
    in_degree = _in_degrees(graph)

    current_layer = sorted(node for node, degree in in_degree.items() if degree == 0)
    result = []
    placed = 0

    while current_layer:
        result.append(current_layer)
        placed += len(current_layer)
        next_layer = []
        for node in current_layer:
            for neighbor in graph[node]:
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    next_layer.append(neighbor)
        current_layer = sorted(set(next_layer))

    if placed != len(in_degree):
        return None
    return result
