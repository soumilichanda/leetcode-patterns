"""
LeetCode 1000: Minimum Cost to Merge Stones
Difficulty: Hard
Pattern: Cluster 65 — Knuth-Style Interval Partition DP & Prefix-Sum Quadrangle Cost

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
                if (j - i) % (k - 1) == 0:
                    best += prefix[j + 1] - prefix[i]
                dp[i][j] = int(best)

        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.mergeStones([3, 2, 4, 1], 2) == 20
    assert sol.mergeStones([3, 2, 4, 1], 3) == -1
    assert sol.mergeStones([3, 5, 1, 2, 6], 3) == 25
    print("LC 1000 verified successfully!")
