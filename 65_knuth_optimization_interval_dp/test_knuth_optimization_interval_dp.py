"""Parameterized pytest suite for Cluster 65: Knuth's Optimization & Interval Split DP."""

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
    ("stones", "k", "expected"),
    [
        ([3, 2, 4, 1], 2, 20),
        ([3, 2, 4, 1], 3, -1),
        ([3, 5, 1, 2, 6], 3, 25),
        ([6, 4, 4, 6], 2, 40),
        ([1], 2, 0),
    ],
)
def test_lc1000_merge_stones(stones: list[int], k: int, expected: int) -> None:
    sol = _load_solution("1000_minimum_cost_to_merge_stones.py")
    assert sol.mergeStones(list(stones), k) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([3, 1, 5, 8], 167),
        ([1, 5], 10),
        ([9, 76, 64, 21], 116718),
        ([7], 7),
        ([0, 0, 0], 0),
    ],
)
def test_lc312_burst_balloons(nums: list[int], expected: int) -> None:
    sol = _load_solution("0312_burst_balloons.py")
    assert sol.maxCoins(list(nums)) == expected
