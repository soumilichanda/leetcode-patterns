"""Parameterized pytest suite for Cluster 80: Binary Tree Width & Next-Right Level Pointers."""

import importlib.util
from pathlib import Path
from typing import List, Optional
import pytest

BASE_DIR = Path(__file__).resolve().parent


def _load_module(filename: str):
    spec = importlib.util.spec_from_file_location(filename[:-3], BASE_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module


def _build_tree(values: List[Optional[int]], node_cls):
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


def _collect_next_levels(root) -> List[List[int]]:
    levels: List[List[int]] = []
    leftmost = root
    while leftmost:
        level: List[int] = []
        curr = leftmost
        while curr:
            level.append(curr.val)
            curr = curr.next
        levels.append(level)
        leftmost = leftmost.left
    return levels


@pytest.mark.parametrize(
    ("values", "expected_levels"),
    [
        ([], []),
        ([1], [[1]]),
        ([1, 2, 3, 4, 5, 6, 7], [[1], [2, 3], [4, 5, 6, 7]]),
    ],
)
def test_lc0116_connect_next_right_pointers(values: List[Optional[int]], expected_levels: List[List[int]]):
    mod = _load_module("0116_populating_next_right_pointers_in_each_node.py")
    root = _build_tree(values, mod.Node)
    connected = mod.Solution().connect(root)
    assert _collect_next_levels(connected) == expected_levels


@pytest.mark.parametrize(
    ("values", "expected_width"),
    [
        ([], 0),
        ([1], 1),
        ([1, 3, 2, 5, 3, None, 9], 4),
        ([1, 3, 2, 5, None, None, 9, 6, None, 7], 7),
        ([1, 3, 2, 5], 2),
    ],
)
def test_lc0662_max_width_of_binary_tree(values: List[Optional[int]], expected_width: int):
    mod = _load_module("0662_maximum_width_of_binary_tree.py")
    root = _build_tree(values, mod.TreeNode)
    assert mod.Solution().widthOfBinaryTree(root) == expected_width
