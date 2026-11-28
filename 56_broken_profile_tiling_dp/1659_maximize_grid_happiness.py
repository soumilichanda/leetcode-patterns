"""
LeetCode 1659: Maximize Grid Happiness
Difficulty: Hard
Pattern: Cluster 56 — Broken Profile & Bitmask Tiling DP (Base-3 Sliding Frontier)

Invariant:
    Maintain a sliding row-profile `mask` of length `n` encoded in base-3:
      0 -> empty cell
      1 -> introvert (+120 base, -30 per neighbor)
      2 -> extrovert (+40 base,  +20 per neighbor)
    At cell (r, c), only the left neighbor (when c > 0) and top neighbor (when r > 0)
    affect delta happiness, and both sit at fixed positions in the base-3 frontier.

Time Complexity: O(m * n * I * E * 3^n) with n <= 5 (3^5 = 243)
Space Complexity: O(m * n * I * E * 3^n)
"""

from functools import lru_cache


class Solution:
    def getMaxGridHappiness(
        self, m: int, n: int, introvertsCount: int, extrovertsCount: int
    ) -> int:
        # Ensure n is the smaller dimension to minimize 3^n profile width
        if n > m:
            m, n = n, m

        high_pow = 3 ** (n - 1)
        total_cells = m * n

        # Pairwise interaction delta between cell type `a` and adjacent neighbor `b`
        # Index: 0=empty, 1=introvert, 2=extrovert
        adj_delta = (
            (0, 0, 0),
            (0, -60, -10),  # introvert next to introvert: -30 - 30; next to extrovert: -30 + 20
            (0, -10, 40),   # extrovert next to introvert: +20 - 30; next to extrovert: +20 + 20
        )

        @lru_cache(maxsize=None)
        def dp(pos: int, intro: int, extro: int, mask: int) -> int:
            if pos == total_cells or (intro == 0 and extro == 0):
                return 0

            r, c = divmod(pos, n)
            up_type = mask // high_pow if r > 0 else 0
            left_type = mask % 3 if c > 0 else 0
            shifted_base = (mask % high_pow) * 3

            # Option 1: Leave cell empty
            best = dp(pos + 1, intro, extro, shifted_base)

            # Option 2: Place an introvert
            if intro > 0:
                gain = 120 + adj_delta[1][up_type] + adj_delta[1][left_type]
                best = max(best, gain + dp(pos + 1, intro - 1, extro, shifted_base + 1))

            # Option 3: Place an extrovert
            if extro > 0:
                gain = 40 + adj_delta[2][up_type] + adj_delta[2][left_type]
                best = max(best, gain + dp(pos + 1, intro, extro - 1, shifted_base + 2))

            return best

        return dp(0, introvertsCount, extrovertsCount, 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.getMaxGridHappiness(2, 3, 1, 2) == 240
    assert sol.getMaxGridHappiness(3, 1, 2, 1) == 260
    assert sol.getMaxGridHappiness(2, 2, 4, 0) == 240
    print("LC 1659 verified successfully!")
