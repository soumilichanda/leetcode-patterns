import importlib.util
from pathlib import Path
import pytest

CLUSTER_DIR = Path(__file__).resolve().parent


def _load(filename: str, module_name: str):
    spec = importlib.util.spec_from_file_location(module_name, CLUSTER_DIR / filename)
    mod = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(mod)
    return mod


lc968 = _load("0968_binary_tree_cameras.py", "lc968")
lc337 = _load("0337_house_robber_iii.py", "lc337")


def test_lc968_single_node():
    assert lc968.Solution().minCameraCover(lc968.TreeNode(0)) == 1


def test_lc968_small_and_skewed_trees():
    T = lc968.TreeNode
    sol = lc968.Solution()
    assert sol.minCameraCover(T(0, T(0, T(0), T(0)))) == 1
    assert sol.minCameraCover(T(0, T(0, T(0, T(0, None, T(0)))))) == 2
    assert sol.minCameraCover(T(0, T(0), T(0))) == 1


def test_lc337_empty_and_single():
    assert lc337.Solution().rob(None) == 0
    assert lc337.Solution().rob(lc337.TreeNode(42)) == 42


@pytest.mark.parametrize(
    "build_tree, expected",
    [
        (lambda T: T(3, T(2, None, T(3)), T(3, None, T(1))), 7),
        (lambda T: T(3, T(4, T(1), T(3)), T(5, None, T(1))), 9),
        (lambda T: T(4, T(1, T(2, T(3)))), 7),
    ],
)
def test_lc337_house_robber_iii(build_tree, expected):
    assert lc337.Solution().rob(build_tree(lc337.TreeNode)) == expected
