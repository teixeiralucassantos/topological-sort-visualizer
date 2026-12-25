"""Topological sort via Kahn algorithm with cycle detection and layering, built from scratch."""

from .topo_sort import layers, topological_sort

__version__ = "0.1.0"

__all__ = ["topological_sort", "layers"]
