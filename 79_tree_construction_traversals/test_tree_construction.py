"""Parameterized pytest suite for Cluster 79: Binary Tree Construction from Traversals."""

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


def _preorder(root) -> List[int]:
    if root is None:
        return []
    return [root.val] + _preorder(root.left) + _preorder(root.right)


def _inorder(root) -> List[int]:
    if root is None:
        return []
    return _inorder(root.left) + [root.val] + _inorder(root.right)


def _postorder(root) -> List[int]:
    if root is None:
        return []
    return _postorder(root.left) + _postorder(root.right) + [root.val]


@pytest.mark.parametrize(
    ("preorder", "inorder"),
    [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([-1], [-1]),
        ([1, 2, 3], [3, 2, 1]),
        ([1, 2, 3], [1, 2, 3]),
    ],
)
def test_lc0105_build_from_preorder_inorder(preorder: List[int], inorder: List[int]):
    mod = _load_module("0105_construct_binary_tree_from_preorder_and_inorder_traversal.py")
    root: Optional[object] = mod.Solution().buildTree(preorder, inorder)
    assert _preorder(root) == preorder
    assert _inorder(root) == inorder


@pytest.mark.parametrize(
    ("inorder", "postorder"),
    [
        ([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]),
        ([-1], [-1]),
        ([3, 2, 1], [3, 2, 1]),
        ([1, 2, 3], [3, 2, 1]),
    ],
)
def test_lc0106_build_from_inorder_postorder(inorder: List[int], postorder: List[int]):
    mod = _load_module("0106_construct_binary_tree_from_inorder_and_postorder_traversal.py")
    root: Optional[object] = mod.Solution().buildTree(inorder, postorder)
    assert _inorder(root) == inorder
    assert _postorder(root) == postorder
