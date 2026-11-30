"""
LeetCode 1039: Minimum Score Triangulation of Polygon
Difficulty: Medium
Pattern: Cluster 58 — Optimal BST & Weighted Interval Partitioning (Polygon Chord DP)

Invariant:
    dp[i][j] = minimum triangulation score of sub-polygon formed by vertices i..j.
    Base edge (i, j) forms triangle (i, k, j) with apex k in (i, j):
        dp[i][j] = min_{i < k < j} (dp[i][k] + dp[k][j] + values[i] * values[k] * values[j])

Time Complexity: O(n^3)
Space Complexity: O(n^2)
"""


class Solution:
    def minScoreTriangulation(self, values: list[int]) -> int:
        n = len(values)
        dp = [[0] * n for _ in range(n)]

        for length in range(3, n + 1):
            for i in range(0, n - length + 1):
                j = i + length - 1
                best = float("inf")
                base_prod = values[i] * values[j]
                for k in range(i + 1, j):
                    score = dp[i][k] + dp[k][j] + base_prod * values[k]
                    if score < best:
                        best = score
                dp[i][j] = int(best)

        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minScoreTriangulation([1, 2, 3]) == 6
    assert sol.minScoreTriangulation([3, 7, 4, 5]) == 144
    assert sol.minScoreTriangulation([1, 3, 1, 4, 1, 5]) == 13
    print("LC 1039 verified successfully!")
