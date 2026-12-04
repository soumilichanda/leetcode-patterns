"""Parameterized pytest suite for Cluster 62: Weighted Interval & Monotonic Stack DP."""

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
    ("start_time", "end_time", "profit", "expected"),
    [
        ([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70], 120),
        ([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60], 150),
        ([1, 1, 1], [2, 3, 4], [5, 6, 4], 6),
        ([4, 2, 4, 8, 2], [5, 5, 5, 10, 8], [1, 2, 8, 10, 4], 18),
    ],
)
def test_lc1235_job_scheduling(
    start_time: list[int], end_time: list[int], profit: list[int], expected: int
) -> None:
    sol = _load_solution("1235_maximum_profit_in_job_scheduling.py")
    assert sol.jobScheduling(list(start_time), list(end_time), list(profit)) == expected


@pytest.mark.parametrize(
    ("difficulties", "d", "expected"),
    [
        ([6, 5, 4, 3, 2, 1], 2, 7),
        ([9, 9, 9], 4, -1),
        ([1, 1, 1], 3, 3),
        ([7, 1, 7, 1, 7, 1], 3, 15),
        ([11, 111, 22, 222, 33, 333, 44, 444], 6, 843),
    ],
)
def test_lc1335_min_difficulty(
    difficulties: list[int], d: int, expected: int
) -> None:
    sol = _load_solution("1335_minimum_difficulty_of_a_job_schedule.py")
    assert sol.minDifficulty(list(difficulties), d) == expected
