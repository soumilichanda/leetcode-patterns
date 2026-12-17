"""Parameterized pytest suite for Cluster 72: Tree Rerooting & Edge Reversal DP."""

import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load_solution(filename: str):
    module_path = CLUSTER_DIR / filename
    spec = importlib.util.spec_from_file_location(module_path.stem, module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module.Solution()


@pytest.mark.parametrize(
    ("edges", "guesses", "k", "expected"),
    [
        (
            [[0, 1], [1, 2], [1, 3], [4, 2]],
            [[1, 3], [0, 1], [1, 0], [2, 4]],
            3,
            3,
        ),
        (
            [[0, 1], [1, 2], [2, 3], [3, 4]],
            [[1, 0], [3, 4], [2, 1], [3, 2]],
            1,
            5,
        ),
        ([[0, 1]], [[0, 1]], 1, 1),
        ([[0, 1]], [[0, 1], [1, 0]], 2, 0),
    ],
)
def test_lc2581_root_count(edges, guesses, k, expected):
    sol = _load_solution("2581_count_number_of_possible_root_nodes.py")
    assert sol.rootCount(edges, guesses, k) == expected


@pytest.mark.parametrize(
    ("n", "edges", "expected"),
    [
        (4, [[2, 0], [2, 1], [1, 3]], [1, 1, 0, 2]),
        (3, [[1, 2], [2, 0]], [2, 0, 1]),
        (2, [[0, 1]], [0, 1]),
        (1, [], [0]),
    ],
)
def test_lc2858_min_edge_reversals(n, edges, expected):
    sol = _load_solution("2858_minimum_edge_reversals.py")
    assert sol.minEdgeReversals(n, edges) == expected
