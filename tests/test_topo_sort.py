from topological_sort_visualizer import layers, topological_sort


class TestTopologicalSort:
    def test_a_valid_dag_produces_an_order_respecting_every_edge(self):
        graph = {
            "shirt": ["belt", "jacket"],
            "belt": ["jacket"],
            "pants": ["belt", "shoes"],
            "shoes": [],
            "jacket": [],
        }
        order, has_cycle = topological_sort(graph)

        assert has_cycle is False
        assert set(order) == set(graph.keys())
        position = {node: i for i, node in enumerate(order)}
        for node, neighbors in graph.items():
            for neighbor in neighbors:
                assert position[node] < position[neighbor]

    def test_detects_a_genuine_cycle(self):
        cyclic_graph = {"a": ["b"], "b": ["c"], "c": ["a"]}
        _, has_cycle = topological_sort(cyclic_graph)
        assert has_cycle is True


class TestLayers:
    def test_a_diamond_graph_groups_into_three_layers(self):
        diamond = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
        assert layers(diamond) == [["a"], ["b", "c"], ["d"]]

    def test_every_nodes_layer_comes_after_every_predecessors_layer(self):
        """The strongest available correctness check: rather than
        trusting a specific expected layering, this independently
        verifies the general property layering must satisfy for
        any DAG - every node's layer index must exceed every one
        of its predecessors' layer indices."""
        diamond = {"a": ["b", "c"], "b": ["d"], "c": ["d"], "d": []}
        result = layers(diamond)
        layer_index = {node: i for i, layer in enumerate(result) for node in layer}
        for node, neighbors in diamond.items():
            for neighbor in neighbors:
                assert layer_index[node] < layer_index[neighbor]

    def test_returns_none_for_a_cyclic_graph(self):
        cyclic_graph = {"a": ["b"], "b": ["c"], "c": ["a"]}
        assert layers(cyclic_graph) is None
