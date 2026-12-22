"""Parameterized pytest suite for Cluster 74: Tree Path DP."""

import importlib.util
from pathlib import Path
import pytest

BASE_DIR = Path(__file__).resolve().parent


def _load_module(filename: str):
    spec = importlib.util.spec_from_file_location(filename[:-3], BASE_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _build_tree(values, node_cls):
    if not values:
        return None
    nodes = [None if v is None else node_cls(v) for v in values]
    kids = nodes[::-1]
    root = kids.pop()
    for node in nodes:
        if node:
            if kids:
                node.left = kids.pop()
            if kids:
                node.right = kids.pop()
    return root


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3], 6),
        ([-10, 9, 20, None, None, 15, 7], 42),
        ([-3], -3),
        ([2, -1], 2),
        ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 48),
    ],
)
def test_lc0124_max_path_sum(values, expected):
    mod = _load_module("0124_binary_tree_maximum_path_sum.py")
    root = _build_tree(values, mod.TreeNode)
    assert mod.Solution().maxPathSum(root) == expected


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1], 0),
        ([1, None, 1, 1, 1, None, None, 1, 1, None, 1, None, None, None, 1], 3),
        ([1, 1, 1, None, 1, None, None, 1, 1, None, 1], 4),
        ([1, 2, None, 3, None, 4], 1),
    ],
)
def test_lc1372_longest_zigzag(values, expected):
    mod = _load_module("1372_longest_zigzag_path_in_a_binary_tree.py")
    root = _build_tree(values, mod.TreeNode)
    assert mod.Solution().longestZigZag(root) == expected
