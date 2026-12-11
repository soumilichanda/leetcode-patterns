"""
LeetCode 233: Number of Digit One
Difficulty: Hard
Pattern: Dynamic Programming ? Digit DP & Tight-Bound State Memoization

Time Complexity: O(log10(n)^2)
Space Complexity: O(log10(n)^2)
"""

from functools import lru_cache


class Solution:
    def countDigitOne(self, n: int) -> int:
        if n <= 0:
            return 0

        digits = list(map(int, str(n)))
        length = len(digits)

        @lru_cache(maxsize=None)
        def dp(pos: int, ones_count: int, tight: bool) -> int:
            if pos == length:
                return ones_count

            upper = digits[pos] if tight else 9
            total = 0
            for d in range(upper + 1):
                total += dp(
                    pos + 1,
                    ones_count + (1 if d == 1 else 0),
                    tight and (d == upper),
                )
            return total

        return dp(0, 0, True)
