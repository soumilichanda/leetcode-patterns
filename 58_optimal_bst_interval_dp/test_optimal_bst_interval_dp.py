"""Parameterized test suite for Cluster 58: Optimal BST & Weighted Interval Partitioning."""

import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load_solution(filename: str):
    module_path = CLUSTER_DIR / filename
    spec = importlib.util.spec_from_file_location(module_path.stem, module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module.Solution()


@pytest.mark.parametrize(
    "arr,expected",
    [
        ([6, 2, 4], 32),
        ([4, 11], 44),
        ([1, 2, 3, 4], 20),
        ([7, 12, 8, 10], 284),
    ],
)
def test_mct_from_leaf_values(arr, expected):
    sol = _load_solution("1130_minimum_cost_tree_from_leaf_values.py")
    assert sol.mctFromLeafValues(arr) == expected


@pytest.mark.parametrize(
    "values,expected",
    [
        ([1, 2, 3], 6),
        ([3, 7, 4, 5], 144),
        ([1, 3, 1, 4, 1, 5], 13),
        ([2, 2, 2, 2], 16),
    ],
)
def test_min_score_triangulation(values, expected):
    sol = _load_solution("1039_minimum_score_triangulation_of_polygon.py")
    assert sol.minScoreTriangulation(values) == expected
