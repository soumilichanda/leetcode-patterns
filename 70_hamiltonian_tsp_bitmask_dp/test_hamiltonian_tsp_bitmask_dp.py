import importlib.util
from pathlib import Path
import pytest

BASE_DIR = Path(__file__).resolve().parent


def _load_solution(filename: str):
    spec = importlib.util.spec_from_file_location(filename[:-3], BASE_DIR / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec and spec.loader
    spec.loader.exec_module(module)
    return module.Solution()


@pytest.mark.parametrize(
    "graph,expected",
    [
        ([[]], 0),
        ([[1], [0]], 1),
        ([[1, 2, 3], [0], [0], [0]], 4),
        ([[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]], 4),
        ([[1, 2], [0, 2], [0, 1]], 2),
    ],
)
def test_shortest_path_visiting_all_nodes(graph, expected: int):
    sol = _load_solution("0847_shortest_path_visiting_all_nodes.py")
    assert sol.shortestPathLength(graph) == expected


@pytest.mark.parametrize(
    "words,expected_len",
    [
        (["alex", "loves", "leetcode"], 17),
        (["catg", "ctaagt", "gcta", "ttca", "atgcatc"], 16),
        (["abc", "bcd", "cde"], 5),
        (["single"], 6),
        (["ab", "ba"], 3),
    ],
)
def test_find_shortest_superstring(words, expected_len: int):
    sol = _load_solution("0943_find_the_shortest_superstring.py")
    ans = sol.shortestSuperstring(words)
    assert len(ans) == expected_len
    for w in words:
        assert w in ans
