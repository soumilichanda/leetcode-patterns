"""
LeetCode 96: Unique Binary Search Trees (+ Generalized Weighted Optimal BST Solver)
Difficulty: Medium (Classic Optimal BST DP Foundation)
Pattern: Cluster 60 — Catalan Interval DP & Knuth-Monotone Optimal BST

Invariants:
    1. Structural BST Count (LC 96):
       Choosing root i in [1..n] partitions keys into (i - 1) left nodes and (n - i) right nodes:
       G(n) = sum_{i=1..n} G(i - 1) * G(n - i), with G(0) = G(1) = 1.
    2. Weighted Optimal BST Expected Search Cost:
       cost[i][j] = min_{i <= r <= j} (cost[i][r-1] + cost[r+1][j]) + sum(freq[i..j])
       Using Knuth's root monotonicity opt[i][j-1] <= opt[i][j] <= opt[i+1][j], total time reduces to O(n^2).

Time Complexity: O(n^2)
Space Complexity: O(n) for LC 96, O(n^2) for weighted OBST table
"""

from __future__ import annotations


class Solution:
    def numTrees(self, n: int) -> int:
        if n <= 1:
            return 1
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1

        for nodes in range(2, n + 1):
            total = 0
            for root in range(1, nodes + 1):
                total += dp[root - 1] * dp[nodes - root]
            dp[nodes] = total

        return dp[n]

    def optimalBSTCost(self, keys: list[int], freq: list[int]) -> int:
        """Compute minimum weighted search cost of a static Optimal BST in O(n^2) time."""
        n = len(keys)
        if n == 0:
            return 0
        if len(freq) != n:
            raise ValueError("keys and freq must have identical length")

        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + freq[i]

        def weight_sum(i: int, j: int) -> int:
            return prefix[j + 1] - prefix[i]

        cost = [[0] * n for _ in range(n)]
        opt = [[0] * n for _ in range(n)]

        for i in range(n):
            cost[i][i] = freq[i]
            opt[i][i] = i

        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                cost[i][j] = 10**18
                w = weight_sum(i, j)
                left_bound = opt[i][j - 1]
                right_bound = opt[i + 1][j]
                for r in range(left_bound, right_bound + 1):
                    left_cost = cost[i][r - 1] if r > i else 0
                    right_cost = cost[r + 1][j] if r < j else 0
                    cand = left_cost + right_cost + w
                    if cand < cost[i][j]:
                        cost[i][j] = cand
                        opt[i][j] = r

        return cost[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numTrees(1) == 1
    assert sol.numTrees(3) == 5
    assert sol.numTrees(4) == 14
    assert sol.optimalBSTCost([10, 12, 20], [34, 8, 50]) == 142
    print("LC 96 & Weighted Optimal BST verified successfully!")
