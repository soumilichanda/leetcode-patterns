"""Parameterized pytest suite for Cluster 76: Binary Tree Views & Coordinate Projection."""

import importlib.util
from pathlib import Path

import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load_module(filename: str):
    spec = importlib.util.spec_from_file_location(filename[:-3], CLUSTER_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _build_tree(values: list[int | None], node_cls):
    if not values or values[0] is None:
        return None
    nodes = [node_cls(v) if v is not None else None for v in values]
    kids = nodes[::-1]
    root = kids.pop()
    for node in nodes:
        if node is not None:
            if kids:
                node.left = kids.pop()
            if kids:
                node.right = kids.pop()
    return root


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], [[9], [3, 15], [20], [7]]),
        ([1, 2, 3, 4, 5, 6, 7], [[4], [2], [1, 5, 6], [3], [7]]),
        ([1, 2, 3, 4, 6, 5, 7], [[4], [2], [1, 5, 6], [3], [7]]),
        ([], []),
    ],
)
def test_lc987_vertical_order_traversal(values: list[int | None], expected: list[list[int]]) -> None:
    mod = _load_module("0987_vertical_order_traversal_of_a_binary_tree.py")
    root = _build_tree(values, mod.TreeNode)
    assert mod.Solution().verticalTraversal(root) == expected


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, None, 3], [1, 3]),
        ([1, 2, 3, 4], [1, 3, 4]),
        ([], []),
    ],
)
def test_lc199_right_side_view(values: list[int | None], expected: list[int]) -> None:
    mod = _load_module("0199_binary_tree_right_side_view.py")
    root = _build_tree(values, mod.TreeNode)
    assert mod.Solution().rightSideView(root) == expected
