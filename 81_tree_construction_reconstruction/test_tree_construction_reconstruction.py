"""Parameterized pytest suite for Cluster 81: Binary Tree Construction & Traversal Reconstruction."""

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
    return [] if not root else [root.val] + _preorder(root.left) + _preorder(root.right)


def _inorder(root) -> List[int]:
    return [] if not root else _inorder(root.left) + [root.val] + _inorder(root.right)


def _postorder(root) -> List[int]:
    return [] if not root else _postorder(root.left) + _postorder(root.right) + [root.val]


@pytest.mark.parametrize(
    ("preorder", "inorder"),
    [
        ([], []),
        ([-1], [-1]),
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([1, 2, 4, 5, 3], [4, 2, 5, 1, 3]),
    ],
)
def test_lc0105_build_tree_preorder_inorder(preorder: List[int], inorder: List[int]):
    mod = _load_module("0105_construct_binary_tree_from_preorder_and_inorder_traversal.py")
    root = mod.Solution().buildTree(preorder, inorder)
    assert _preorder(root) == preorder
    assert _inorder(root) == inorder


@pytest.mark.parametrize(
    ("inorder", "postorder"),
    [
        ([], []),
        ([-1], [-1]),
        ([9, 3, 15, 20, 7], [9, 15, 7, 20, 3]),
        ([4, 2, 5, 1, 3], [4, 5, 2, 3, 1]),
    ],
)
def test_lc0106_build_tree_inorder_postorder(inorder: List[int], postorder: List[int]):
    mod = _load_module("0106_construct_binary_tree_from_inorder_and_postorder_traversal.py")
    root = mod.Solution().buildTree(inorder, postorder)
    assert _inorder(root) == inorder
    assert _postorder(root) == postorder
