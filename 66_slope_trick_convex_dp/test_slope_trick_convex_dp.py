"""Parameterized verification suite for Cluster 66: Slope Trick & Convex Piecewise-Linear DP."""

import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load_solution(filename: str):
    spec = importlib.util.spec_from_file_location(filename, CLUSTER_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module.Solution()


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([3, 2, 4, 5, 0], 4),
        ([2, 2, 3, 4], 0),
        ([0], 0),
        ([5, 4, 3, 2, 1], 0),
        ([10, 1, 10, 1, 10], 18),
    ],
)
def test_lc_2263_convert_array(nums, expected):
    sol = _load_solution("2263_make_array_non_decreasing_or_non_increasing.py")
    assert sol.convertArray(nums) == expected


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([1, 2, 3, -1, 2], 3, 22),
        ([12, -2, -2, -2, -2], 5, 64),
        ([-1, -2, -3], 1, -1),
        ([5, -3, 8, 2, -1, 4], 3, 42),
    ],
)
def test_lc_3077_maximum_strength(nums, k, expected):
    sol = _load_solution("3077_maximum_strength_of_k_disjoint_subarrays.py")
    assert sol.maximumStrength(nums, k) == expected
