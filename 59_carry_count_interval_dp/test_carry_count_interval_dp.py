"""Parameterized test suite for Cluster 59: 3D Carry-Count & Interval Partition DP."""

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
    "s,expected",
    [
        ("aaabbb", 2),
        ("aba", 2),
        ("abcabc", 5),
        ("a", 1),
        ("tbgtgb", 4),
    ],
)
def test_strange_printer(s, expected):
    sol = _load_solution("0664_strange_printer.py")
    assert sol.strangePrinter(s) == expected


@pytest.mark.parametrize(
    "boxes,expected",
    [
        ([1, 3, 2, 2, 2, 3, 4, 3, 1], 23),
        ([1, 1, 1], 9),
        ([1], 1),
        ([1, 2, 1, 2, 1], 11),
    ],
)
def test_remove_boxes(boxes, expected):
    sol = _load_solution("0546_remove_boxes.py")
    assert sol.removeBoxes(boxes) == expected
