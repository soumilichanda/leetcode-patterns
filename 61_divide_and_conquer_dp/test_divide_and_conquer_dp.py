"""Parameterized pytest suite for Cluster 61: Divide & Conquer DP Optimization."""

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
    ("houses", "k", "expected"),
    [
        ([1, 4, 8, 10, 20], 3, 5),
        ([2, 3, 5, 12, 18], 2, 9),
        ([7, 4, 6, 1], 1, 8),
        ([3, 6, 14, 10], 4, 0),
        ([10, 20, 30, 40, 50], 2, 30),
    ],
)
def test_lc1478_allocate_mailboxes_dnc_dp(houses: list[int], k: int, expected: int) -> None:
    sol = _load_solution("1478_allocate_mailboxes.py")
    assert sol.minDistance(list(houses), k) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([9, 1, 2, 3, 9], 3, 20.0),
        ([1, 2, 3, 4, 5, 6, 7], 4, 20.5),
        ([5], 1, 5.0),
        ([4, 1, 7, 5, 6, 2, 3], 4, 18.166666666666668),
        ([10, 10, 10], 2, 20.0),
    ],
)
def test_lc813_largest_sum_of_averages_dnc_dp(
    nums: list[int], k: int, expected: float
) -> None:
    sol = _load_solution("0813_largest_sum_of_averages.py")
    assert sol.largestSumOfAverages(list(nums), k) == pytest.approx(expected, rel=1e-6)
