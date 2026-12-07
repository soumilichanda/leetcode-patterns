"""
Cluster 64 — Dynamic Programming: Li Chao Segment Tree (Dynamic Hull Line Queries)
Pattern: Segment Tree over Function Space y = m*x + b (Non-Monotonic Slopes)

Time Complexity: O(log C) per line insertion & point query (C = coordinate domain span)
Space Complexity: O(N log C) dynamic node allocation
"""

from dataclasses import dataclass
from typing import Optional


@dataclass
class Line:
    m: int
    b: int

    def eval(self, x: int) -> int:
        return self.m * x + self.b


class _LiChaoNode:
    __slots__ = ("line", "left", "right")

    def __init__(self, line: Line):
        self.line: Line = line
        self.left: Optional["_LiChaoNode"] = None
        self.right: Optional["_LiChaoNode"] = None


class LiChaoTree:
    """Dynamic Li Chao Segment Tree supporting both min-hull and max-hull queries."""

    def __init__(self, x_min: int = -10**6, x_max: int = 10**6, minimize: bool = True):
        self.x_min = x_min
        self.x_max = x_max
        self.minimize = minimize
        default_b = 10**30 if minimize else -(10**30)
        self.root = _LiChaoNode(Line(0, default_b))

    def _is_better(self, candidate: int, current: int) -> bool:
        return candidate < current if self.minimize else candidate > current

    def add_line(self, m: int, b: int) -> None:
        self._insert(self.root, self.x_min, self.x_max, Line(m, b))

    def _insert(self, node: _LiChaoNode, l: int, r: int, new_line: Line) -> None:
        mid = (l + r) // 2
        left_better = self._is_better(new_line.eval(l), node.line.eval(l))
        mid_better = self._is_better(new_line.eval(mid), node.line.eval(mid))

        if mid_better:
            node.line, new_line = new_line, node.line

        if l == r:
            return

        if left_better != mid_better:
            if node.left is None:
                node.left = _LiChaoNode(new_line)
            else:
                self._insert(node.left, l, mid, new_line)
        else:
            if node.right is None:
                node.right = _LiChaoNode(new_line)
            else:
                self._insert(node.right, mid + 1, r, new_line)

    def query(self, x: int) -> int:
        return self._query(self.root, self.x_min, self.x_max, x)

    def _query(self, node: Optional[_LiChaoNode], l: int, r: int, x: int) -> int:
        if node is None:
            return 10**30 if self.minimize else -(10**30)

        res = node.line.eval(x)
        if l == r:
            return res

        mid = (l + r) // 2
        if x <= mid:
            sub = self._query(node.left, l, mid, x)
        else:
            sub = self._query(node.right, mid + 1, r, x)

        return sub if self._is_better(sub, res) else res


if __name__ == "__main__":
    min_hull = LiChaoTree(x_min=-100, x_max=100, minimize=True)
    min_hull.add_line(2, 3)    # y = 2x + 3
    min_hull.add_line(-1, 6)   # y = -x + 6
    min_hull.add_line(0, 4)    # y = 4

    assert min_hull.query(-2) == -1
    assert min_hull.query(1) == 4
    assert min_hull.query(5) == 1

    max_hull = LiChaoTree(x_min=-100, x_max=100, minimize=False)
    max_hull.add_line(2, 1)
    max_hull.add_line(-3, 10)
    assert max_hull.query(0) == 10
    assert max_hull.query(4) == 9
    print("Li Chao Segment Tree verified successfully!")
