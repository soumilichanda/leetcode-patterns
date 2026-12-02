"""Parameterized pytest suite for Cluster 60: Optimal BST & Knuth-Yao Interval Partition DP."""

import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load_solution(filename: str):
    spec = importlib.util.spec_from_file_location(filename[:-3], CLUSTER_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module.Solution()


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (0, 1),
        (1, 1),
        (2, 2),
        (3, 5),
        (4, 14),
        (5, 42),
        (6, 132),
    ],
)
def test_lc96_unique_bst_catalan_counts(n: int, expected: int) -> None:
    sol = _load_solution("0096_unique_binary_search_trees.py")
    assert sol.numTrees(n) == expected


@pytest.mark.parametrize(
    ("keys", "freq", "expected_cost"),
    [
        ([], [], 0),
        ([10], [25], 25),
        ([10, 20], [30, 10], 50),
        ([10, 12, 20], [34, 8, 50], 142),
        ([1, 2, 3, 4], [4, 2, 6, 3], 26),
    ],
)
def test_weighted_optimal_bst_knuth_monotone(
    keys: list[int], freq: list[int], expected_cost: int
) -> None:
    sol = _load_solution("0096_unique_binary_search_trees.py")
    assert sol.optimalBSTCost(keys, freq) == expected_cost


@pytest.mark.parametrize(
    ("n", "cuts", "expected"),
    [
        (7, [1, 3, 4, 5], 16),
        (9, [5, 6, 1, 4, 2], 22),
        (10, [5], 10),
        (20, [2, 8, 10, 14, 18], 52),
        (100, [25, 50, 75], 200),
    ],
)
def test_lc1547_min_cost_cut_stick_knuth_yao(n: int, cuts: list[int], expected: int) -> None:
    sol = _load_solution("1547_minimum_cost_to_cut_a_stick.py")
    assert sol.minCost(n, cuts) == expected

