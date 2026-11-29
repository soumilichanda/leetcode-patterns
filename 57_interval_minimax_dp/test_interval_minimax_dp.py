"""Parameterized test suite for Cluster 57: Interval DP & Minimax Cost."""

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
    "stones,k,expected",
    [
        ([3, 2, 4, 1], 2, 20),
        ([3, 2, 4, 1], 3, -1),
        ([3, 5, 1, 2, 6], 3, 25),
        ([1], 2, 0),
        ([6, 4, 4, 6], 2, 40),
    ],
)
def test_merge_stones(stones, k, expected):
    sol = _load_solution("1000_minimum_cost_to_merge_stones.py")
    assert sol.mergeStones(stones, k) == expected


@pytest.mark.parametrize(
    "n,expected",
    [
        (1, 0),
        (2, 1),
        (3, 2),
        (4, 4),
        (10, 16),
        (16, 34),
    ],
)
def test_guess_number_higher_or_lower_ii(n, expected):
    sol = _load_solution("0375_guess_number_higher_or_lower_ii.py")
    assert sol.getMoneyAmount(n) == expected
