"""
LeetCode 1547: Minimum Cost to Cut a Stick
Difficulty: Hard
Pattern: Cluster 60 — Knuth-Yao Quadrangle Inequality Interval DP Optimization

Invariant:
    Augment sorted cuts with endpoints 0 and n: c = [0] + sorted(cuts) + [n].
    For sub-interval (i, j) with j - i >= 2:
        dp[i][j] = (c[j] - c[i]) + min_{opt[i][j-1] <= r <= opt[i+1][j]} (dp[i][r] + dp[r][j])
    Because w(i, j) = c[j] - c[i] satisfies the quadrangle inequality, the optimal split point
    opt[i][j] is monotonic across sub-intervals, reducing time from O(k^3) to O(k^2).

Time Complexity: O(k^2) where k = len(cuts)
Space Complexity: O(k^2)
"""

from __future__ import annotations


class Solution:
    def minCost(self, n: int, cuts: list[int]) -> int:
        c = [0] + sorted(cuts) + [n]
        m = len(c)

        dp = [[0] * m for _ in range(m)]
        opt = [[0] * m for _ in range(m)]

        for i in range(m - 2):
            opt[i][i + 2] = i + 1
            dp[i][i + 2] = c[i + 2] - c[i]

        for length in range(3, m):
            for i in range(m - length):
                j = i + length
                dp[i][j] = 10**18
                span_cost = c[j] - c[i]
                left_r = opt[i][j - 1]
                right_r = opt[i + 1][j]
                for r in range(left_r, right_r + 1):
                    cand = dp[i][r] + dp[r][j] + span_cost
                    if cand < dp[i][j]:
                        dp[i][j] = cand
                        opt[i][j] = r

        return dp[0][m - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minCost(7, [1, 3, 4, 5]) == 16
    assert sol.minCost(9, [5, 6, 1, 4, 2]) == 22
    print("LC 1547 (Knuth-Yao Interval DP) verified successfully!")
