"""Parameterized pytest suite for Cluster 75: Binary Tree Serialization & Reconstruction."""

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


def _to_inorder(root):
    if not root:
        return []
    return _to_inorder(root.left) + [root.val] + _to_inorder(root.right)


@pytest.mark.parametrize(
    "values",
    [
        [],
        [1],
        [1, 2, 3, None, None, 4, 5],
        [-10, 9, 20, None, None, 15, 7],
    ],
)
def test_lc0297_codec_roundtrip(values):
    mod = _load_module("0297_serialize_and_deserialize_binary_tree.py")
    codec = mod.Codec()
    root = _build_tree(values, mod.TreeNode)
    encoded = codec.serialize(root)
    decoded = codec.deserialize(encoded)
    assert codec.serialize(decoded) == encoded


@pytest.mark.parametrize(
    ("preorder", "inorder"),
    [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([-1], [-1]),
        ([1, 2, 3], [3, 2, 1]),
        ([1, 2, 3], [1, 2, 3]),
    ],
)
def test_lc0105_build_tree(preorder, inorder):
    mod = _load_module("0105_construct_binary_tree_from_preorder_and_inorder.py")
    root = mod.Solution().buildTree(preorder, inorder)
    assert _to_inorder(root) == inorder
