import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load_solution(filename: str):
    spec = importlib.util.spec_from_file_location(filename, CLUSTER_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module.Solution()


@pytest.mark.parametrize(
    "arr,expected",
    [
        ([3, 1, 2, 4], 17),
        ([11, 81, 94, 43, 3], 444),
        ([5], 5),
        ([2, 2, 2], 12),
    ],
)
def test_lc_907_sum_of_subarray_minimums(arr, expected):
    sol = _load_solution("0907_sum_of_subarray_minimums.py")
    assert sol.sumSubarrayMins(arr) == expected


@pytest.mark.parametrize(
    "nums,expected",
    [
        ([1, 2, 3], 4),
        ([1, 3, 3], 4),
        ([4, -2, -3, 4, 1], 59),
        ([7], 0),
        ([-5, -5], 0),
    ],
)
def test_lc_2104_sum_of_subarray_ranges(nums, expected):
    sol = _load_solution("2104_sum_of_subarray_ranges.py")
    assert sol.subArrayRanges(nums) == expected
