"""
LeetCode 790: Domino and Tromino Tiling
Difficulty: Medium
Pattern: Cluster 56 — Broken Profile & Bitmask Tiling DP

Invariant:
    Track three column-boundary profiles modulo 10^9 + 7:
      - full: both top and bottom cells of column i are covered
      - top_missing: only bottom cell of column i is covered
      - bottom_missing: only top cell of column i is covered
    Transitions:
      full[i]           = full[i-1] + full[i-2] + top_missing[i-1] + bottom_missing[i-1]
      top_missing[i]    = full[i-2] + bottom_missing[i-1]
      bottom_missing[i] = full[i-2] + top_missing[i-1]

Time Complexity: O(n)
Space Complexity: O(1)
"""

MOD = 1_000_000_007


class Solution:
    def numTilings(self, n: int) -> int:
        if n <= 2:
            return n

        full_prev2 = 1  # n = 1
        full_prev1 = 2  # n = 2
        top_missing = 1
        bottom_missing = 1

        for _ in range(3, n + 1):
            next_full = (full_prev1 + full_prev2 + top_missing + bottom_missing) % MOD
            next_top = (full_prev2 + bottom_missing) % MOD
            next_bottom = (full_prev2 + top_missing) % MOD

            full_prev2, full_prev1 = full_prev1, next_full
            top_missing, bottom_missing = next_top, next_bottom

        return full_prev1


if __name__ == "__main__":
    sol = Solution()
    assert sol.numTilings(1) == 1
    assert sol.numTilings(2) == 2
    assert sol.numTilings(3) == 5
    assert sol.numTilings(4) == 11
    print("LC 790 verified successfully!")
