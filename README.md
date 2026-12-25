# topological-sort-visualizer

A topological sort tool - built entirely from scratch - orders a
directed graph's nodes so every edge points from an earlier node
to a later one, using Kahn's algorithm, and also groups nodes into
layers for visualization: each layer is every node that becomes
ready to process at the same point in the algorithm.

## Decisions worth knowing

- **Only in-degree-zero nodes are ever safe to place next**: a
  node with a remaining incoming edge still has an unplaced
  prerequisite - placing it would break the ordering guarantee.
- **Removing a node's outgoing edges can make its neighbors newly
  ready**: a neighbor might have had several prerequisites, only
  one of which was just placed - `topological_sort` decrements
  every neighbor's in-degree and only enqueues it once that count
  hits zero, meaning its last prerequisite has just been satisfied.
- **A cycle is detected by comparing the result's length to the
  node count, not a separate DFS pass**: every node in a cycle
  keeps at least one incoming edge forever, so Kahn's algorithm
  simply runs out of ready nodes before placing everyone - a direct,
  reliable sign a cycle exists.
- **Layering groups nodes by "round," not longest-path depth**:
  every node ready at the start of a given pass belongs together in
  that layer, which is what a dependency visualizer actually wants
  to show as "things that could run in parallel."

## Usage

```python
from topological_sort_visualizer import topological_sort, layers

order, has_cycle = topological_sort(build_graph)
parallel_layers = layers(build_graph)
```

## Tests

`pytest` (5 tests, including a general correctness check over the
layering property itself) plus an end-to-end demo: a software build
dependency graph with its valid build order and parallelizable
layers shown, and a circular dependency correctly detected.

- `test_every_nodes_layer_comes_after_every_predecessors_layer` is
  the strongest available correctness check - rather than trusting
  one specific expected layering, it verifies the general property
  any correct layering of any DAG must satisfy.

## Known limitations

- Ties are broken by sorting node identifiers, giving a
  deterministic but otherwise arbitrary order among nodes that have
  no dependency relationship to each other.
- Doesn't identify which specific nodes form a detected cycle, only
  that the graph as a whole contains at least one.
