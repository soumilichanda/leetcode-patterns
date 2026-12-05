"""
LeetCode 1499: Max Value of Equation
Difficulty: Hard
Pattern: Cluster 63 — Monotonic Deque / Convex Hull Slope-Intercept Optimization

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import deque
from typing import Deque, List, Tuple


class Solution:
    def findMaxValueOfEquation(self, points: List[List[int]], k: int) -> int:
        # Monotonic decreasing deque storing (y_i - x_i, x_i)
        dq: Deque[Tuple[int, int]] = deque()
        max_val = float("-inf")

        for x, y in points:
            while dq and x - dq[0][1] > k:
                dq.popleft()

            if dq:
                max_val = max(max_val, dq[0][0] + y + x)

            diff = y - x
            while dq and dq[-1][0] <= diff:
                dq.pop()

            dq.append((diff, x))

        return int(max_val)


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMaxValueOfEquation([[1, 3], [2, 0], [5, 10], [6, -10]], 1) == 4
    assert sol.findMaxValueOfEquation([[0, 0], [3, 0], [9, 2]], 3) == 3
    print("LC 1499 verified successfully!")
