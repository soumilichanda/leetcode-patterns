"""
LeetCode 2945 / Dynamic Hull DP: Non-Monotonic Linear Envelope Optimization
Difficulty: Hard
Pattern: Cluster 64 — Li Chao Segment Tree / Dynamic Convex Hull DP

Time Complexity: O(n log C)
Space Complexity: O(n log C)
"""

from typing import List
from li_chao_tree_line_queries import LiChaoTree


class Solution:
    def findMaximumLength(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i, val in enumerate(nums):
            prefix[i + 1] = prefix[i] + val

        # Monotonic / dynamic lower-envelope transition via prefix-sum jump invariant
        dp = [0] * (n + 1)
        last_sum = [0] * (n + 1)
        best_prev = [0] * (n + 2)

        import bisect

        for i in range(1, n + 1):
            best_prev[i] = max(best_prev[i], best_prev[i - 1])
            j = best_prev[i]
            dp[i] = dp[j] + 1
            last_sum[i] = prefix[i] - prefix[j]

            target = prefix[i] + last_sum[i]
            idx = bisect.bisect_left(prefix, target, i + 1, n + 1)
            if idx <= n:
                best_prev[idx] = max(best_prev[idx], i)

        return dp[n]

    def minCostWithNonMonotonicSlopes(self, x_coords: List[int], slopes: List[int], intercepts: List[int]) -> List[int]:
        """Evaluate min_{j <= i} (slopes[j] * x_coords[i] + intercepts[j]) under arbitrary slope ordering."""
        if not x_coords:
            return []
        lo, hi = min(x_coords), max(x_coords)
        tree = LiChaoTree(x_min=lo, x_max=hi, minimize=True)
        ans: List[int] = []
        for x, m, b in zip(x_coords, slopes, intercepts):
            tree.add_line(m, b)
            ans.append(tree.query(x))
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMaximumLength([5, 2, 2]) == 1
    assert sol.findMaximumLength([1, 2, 3, 4]) == 4
    assert sol.findMaximumLength([4, 3, 2, 6]) == 3
    assert sol.minCostWithNonMonotonicSlopes([1, 5, 2], [3, -2, 1], [4, 20, 0]) == [7, 10, 2]
    print("Cluster 64 Li Chao DP transitions verified successfully!")
