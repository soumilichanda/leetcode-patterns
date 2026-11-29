"""
LeetCode 375: Guess Number Higher or Lower II
Difficulty: Medium
Pattern: Cluster 57 — Interval DP & Minimax Cost (Adversarial Range Minimax)

Invariant:
    dp[i][j] = minimum money required to guarantee a win over range [i, j].
    Choosing guess x in [i, j] yields adversarial cost:
        cost(x) = x + max(dp[i][x - 1], dp[x + 1][j])
    Since dp[i][x - 1] is non-decreasing in x and dp[x + 1][j] is non-increasing,
    optimal pivots always lie in the upper half [i + (j - i) // 2, j - 1].

Time Complexity: O(n^3)
Space Complexity: O(n^2)
"""


class Solution:
    def getMoneyAmount(self, n: int) -> int:
        dp = [[0] * (n + 2) for _ in range(n + 2)]

        for length in range(2, n + 1):
            for i in range(1, n - length + 2):
                j = i + length - 1
                best = float("inf")
                start_pivot = i + (j - i) // 2
                for x in range(start_pivot, j):
                    worst_branch = x + max(dp[i][x - 1], dp[x + 1][j])
                    if worst_branch < best:
                        best = worst_branch
                dp[i][j] = int(best)

        return dp[1][n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.getMoneyAmount(1) == 0
    assert sol.getMoneyAmount(2) == 1
    assert sol.getMoneyAmount(10) == 16
    print("LC 375 verified successfully!")
