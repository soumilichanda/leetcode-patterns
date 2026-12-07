import importlib.util
from pathlib import Path
import sys
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent
if str(CLUSTER_DIR) not in sys.path:
    sys.path.insert(0, str(CLUSTER_DIR))


def _load(filename: str, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, CLUSTER_DIR / filename)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


li_chao_mod = _load("li_chao_tree_line_queries.py", "li_chao_mod")
dp_mod = _load("2945_find_maximum_non_decreasing_array_length_li_chao.py", "dp_mod")


@pytest.mark.parametrize(
    "lines, x, expected_min",
    [
        ([(2, 3), (-1, 6), (0, 4)], -2, -1),
        ([(2, 3), (-1, 6), (0, 4)], 1, 4),
        ([(2, 3), (-1, 6), (0, 4)], 5, 1),
        ([(5, -10), (-4, 25), (1, 2), (-1, 8)], 3, 5),
    ],
)
def test_li_chao_min_hull(lines, x, expected_min):
    tree = li_chao_mod.LiChaoTree(x_min=-1000, x_max=1000, minimize=True)
    for m, b in lines:
        tree.add_line(m, b)
    assert tree.query(x) == expected_min


@pytest.mark.parametrize(
    "nums, expected",
    [
        ([5, 2, 2], 1),
        ([1, 2, 3, 4], 4),
        ([4, 3, 2, 6], 3),
        ([2, 7, 2, 6, 3, 5], 4),
    ],
)
def test_find_maximum_length(nums, expected):
    sol = dp_mod.Solution()
    assert sol.findMaximumLength(nums) == expected
