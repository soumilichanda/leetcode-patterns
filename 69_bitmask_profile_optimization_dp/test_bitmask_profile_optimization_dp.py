import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).parent


def _load_module(filename: str):
    spec = importlib.util.spec_from_file_location(filename[:-3], CLUSTER_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module


lc1349 = _load_module("1349_maximum_students_taking_exam.py")
lc1434 = _load_module("1434_number_of_ways_to_wear_different_hats.py")


@pytest.mark.parametrize(
    "seats,expected",
    [
        (
            [
                ["#", ".", "#", "#", ".", "#"],
                [".", "#", "#", "#", "#", "."],
                ["#", ".", "#", "#", ".", "#"],
            ],
            4,
        ),
        ([[".", "#"], ["#", "#"], ["#", "."], ["#", "#"], [".", "#"]], 3),
        (
            [
                ["#", ".", ".", ".", "#"],
                [".", "#", ".", "#", "."],
                [".", ".", "#", ".", "."],
                [".", "#", ".", "#", "."],
                ["#", ".", ".", ".", "#"],
            ],
            10,
        ),
        ([["#", "#"], ["#", "#"]], 0),
        ([["."]], 1),
    ],
)
def test_max_students_taking_exam(seats, expected):
    assert lc1349.Solution().maxStudents(seats) == expected


@pytest.mark.parametrize(
    "hats,expected",
    [
        ([[3, 4], [4, 5], [5]], 1),
        ([[3, 5, 1], [3, 5]], 4),
        ([[1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4]], 24),
        ([[1], [1]], 0),
        ([[10, 20, 30]], 3),
    ],
)
def test_number_of_ways_to_wear_hats(hats, expected):
    assert lc1434.Solution().numberWays(hats) == expected
