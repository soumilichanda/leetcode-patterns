"""
LeetCode 1000: Minimum Cost to Merge Stones
Difficulty: Hard
Pattern: Cluster 57 — Interval DP & Minimax Cost (K-Pile Prefix-Sum Interval Merge)

Invariant:
    Each merge reduces total piles by (k - 1). Thus, stones[i..j] can be reduced
    to a single pile iff (j - i) % (k - 1) == 0.
    Let dp[i][j] = minimum cost to merge stones[i..j] into ((j - i) % (k - 1)) + 1 piles.
    Split points m advance by (k - 1) so the left subproblem [i..m] always collapses
    into 1 pile before combining with [m+1..j].

Time Complexity: O(n^3 / k)
Space Complexity: O(n^2)
"""

from typing import List


class Solution:
    def mergeStones(self, stones: List[int], k: int) -> int:
        n = len(stones)
        if (n - 1) % (k - 1) != 0:
            return -1

        prefix = [0] * (n + 1)
        for i, val in enumerate(stones):
            prefix[i + 1] = prefix[i] + val

        dp = [[0] * n for _ in range(n)]

        for length in range(k, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                best = float("inf")
                for m in range(i, j, k - 1):
                    cost = dp[i][m] + dp[m + 1][j]
                    if cost < best:
                        best = cost
                dp[i][j] = int(best)
                if (j - i) % (k - 1) == 0:
                    dp[i][j] += prefix[j + 1] - prefix[i]

        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.mergeStones([3, 2, 4, 1], 2) == 20
    assert sol.mergeStones([3, 2, 4, 1], 3) == -1
    assert sol.mergeStones([3, 5, 1, 2, 6], 3) == 25
    print("LC 1000 verified successfully!")
