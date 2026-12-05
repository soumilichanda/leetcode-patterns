"""Parameterized pytest suite for Cluster 63: Convex Hull Trick & Monotonic Deque DP."""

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
    ("points", "k", "expected"),
    [
        ([[1, 3], [2, 0], [5, 10], [6, -10]], 1, 4),
        ([[0, 0], [3, 0], [9, 2]], 3, 3),
        ([[-19, 9], [-15, -19], [-5, -8]], 10, -6),
        ([[-17, 5], [-10, -8], [-5, -13], [-2, 7], [8, -14]], 4, -3),
    ],
)
def test_lc1499_max_value_of_equation(
    points: list[list[int]], k: int, expected: int
) -> None:
    sol = _load_solution("1499_max_value_of_equation.py")
    assert sol.findMaxValueOfEquation([list(p) for p in points], k) == expected


@pytest.mark.parametrize(
    ("boxes", "ports_count", "max_boxes", "max_weight", "expected"),
    [
        ([[1, 1], [2, 1], [1, 1]], 2, 3, 3, 4),
        ([[1, 2], [3, 3], [3, 1], [3, 1], [2, 4]], 3, 3, 6, 6),
        ([[1, 4], [1, 2], [2, 1], [2, 1], [3, 2], [3, 4]], 3, 6, 7, 6),
        (
            [
                [2, 4],
                [2, 5],
                [3, 1],
                [3, 2],
                [3, 7],
                [3, 1],
                [4, 4],
                [1, 3],
                [5, 2],
            ],
            5,
            5,
            7,
            14,
        ),
    ],
)
def test_lc1687_box_delivering(
    boxes: list[list[int]],
    ports_count: int,
    max_boxes: int,
    max_weight: int,
    expected: int,
) -> None:
    sol = _load_solution("1687_delivering_boxes_from_storage_to_ports.py")
    assert (
        sol.boxDelivering([list(b) for b in boxes], ports_count, max_boxes, max_weight)
        == expected
    )
