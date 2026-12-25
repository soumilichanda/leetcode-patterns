import importlib.util
from pathlib import Path
import pytest

BASE = Path(__file__).parent


def _load(filename: str):
    spec = importlib.util.spec_from_file_location(filename, BASE / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


lc236 = _load("0236_lowest_common_ancestor_of_a_binary_tree.py")
lc235 = _load("0235_lowest_common_ancestor_of_a_bst.py")


def _build_bt():
    T = lc236.TreeNode
    n = {v: T(v) for v in (3, 5, 1, 6, 2, 0, 8, 7, 4)}
    n[3].left, n[3].right = n[5], n[1]
    n[5].left, n[5].right = n[6], n[2]
    n[1].left, n[1].right = n[0], n[8]
    n[2].left, n[2].right = n[7], n[4]
    return n[3], n


def _build_bst():
    T = lc235.TreeNode
    n = {v: T(v) for v in (6, 2, 8, 0, 4, 7, 9, 3, 5)}
    n[6].left, n[6].right = n[2], n[8]
    n[2].left, n[2].right = n[0], n[4]
    n[8].left, n[8].right = n[7], n[9]
    n[4].left, n[4].right = n[3], n[5]
    return n[6], n


@pytest.mark.parametrize("p_val,q_val,expected", [(5, 1, 3), (5, 4, 5), (6, 4, 5), (7, 8, 3)])
def test_lc236_lca_bt(p_val, q_val, expected):
    root, nodes = _build_bt()
    ans = lc236.Solution().lowestCommonAncestor(root, nodes[p_val], nodes[q_val])
    assert ans is nodes[expected]


@pytest.mark.parametrize("p_val,q_val,expected", [(2, 8, 6), (2, 4, 2), (3, 5, 4), (0, 9, 6)])
def test_lc235_lca_bst(p_val, q_val, expected):
    root, nodes = _build_bst()
    ans = lc235.Solution().lowestCommonAncestor(root, nodes[p_val], nodes[q_val])
    assert ans is nodes[expected]
