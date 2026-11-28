"""Parameterized test suite for Cluster 56: Broken Profile & Bitmask Tiling DP."""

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
    "n,expected",
    [
        (1, 1),
        (2, 2),
        (3, 5),
        (4, 11),
        (5, 24),
        (30, 312342182),
    ],
)
def test_domino_and_tromino_tiling(n, expected):
    sol = _load_solution("0790_domino_and_tromino_tiling.py")
    assert sol.numTilings(n) == expected


@pytest.mark.parametrize(
    "m,n,intro,extro,expected",
    [
        (2, 3, 1, 2, 240),
        (3, 1, 2, 1, 260),
        (2, 2, 4, 0, 240),
        (1, 1, 1, 1, 120),
        (3, 3, 0, 0, 0),
    ],
)
def test_maximize_grid_happiness(m, n, intro, extro, expected):
    sol = _load_solution("1659_maximize_grid_happiness.py")
    assert sol.getMaxGridHappiness(m, n, intro, extro) == expected
