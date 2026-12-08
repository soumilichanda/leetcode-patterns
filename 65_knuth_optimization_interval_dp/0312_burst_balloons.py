"""
LeetCode 312: Burst Balloons
Difficulty: Hard
Pattern: Cluster 65 — Reverse-Boundary Interval DP (Optimal Split Point)

Time Complexity: O(n^3)
Space Complexity: O(n^2)
"""

from typing import List


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        arr = [1] + [x for x in nums if x > 0] + [1]
        n = len(arr)
        dp = [[0] * n for _ in range(n)]

        for length in range(2, n):
            for left in range(0, n - length):
                right = left + length
                edge_prod = arr[left] * arr[right]
                best = 0
                for k in range(left + 1, right):
                    coins = dp[left][k] + dp[k][right] + edge_prod * arr[k]
                    if coins > best:
                        best = coins
                dp[left][right] = best

        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxCoins([3, 1, 5, 8]) == 167
    assert sol.maxCoins([1, 5]) == 10
    print("LC 312 verified successfully!")
