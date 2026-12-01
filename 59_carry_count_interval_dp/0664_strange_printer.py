"""
LeetCode 664: Strange Printer
Difficulty: Hard
Pattern: Cluster 59 — 3D Carry-Count & Interval Partition DP (Boundary-Match Interval DP)

Invariant:
    Compress consecutive duplicate characters so s[i] != s[i + 1].
    dp[i][j] = minimum turns to print compressed substring s[i..j].
    Baseline: print s[i] alone -> 1 + dp[i + 1][j].
    If s[k] == s[i] for k in (i + 1 .. j), the turn printing s[i] can span to k:
        dp[i][j] = min(dp[i][j], dp[i + 1][k - 1] + dp[k][j])

Time Complexity: O(n^3)
Space Complexity: O(n^2)
"""


class Solution:
    def strangePrinter(self, s: str) -> int:
        if not s:
            return 0

        # Compress consecutive identical characters
        compressed: list[str] = []
        for ch in s:
            if not compressed or compressed[-1] != ch:
                compressed.append(ch)

        n = len(compressed)
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1

        for length in range(2, n + 1):
            for i in range(n - length + 1):
                j = i + length - 1
                dp[i][j] = 1 + dp[i + 1][j]
                for k in range(i + 1, j + 1):
                    if compressed[k] == compressed[i]:
                        left_part = dp[i + 1][k - 1] if k > i + 1 else 0
                        dp[i][j] = min(dp[i][j], left_part + dp[k][j])

        return dp[0][n - 1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.strangePrinter("aaabbb") == 2
    assert sol.strangePrinter("aba") == 2
    assert sol.strangePrinter("abcabc") == 5
    print("LC 664 verified successfully!")
