"""
LeetCode 902: Numbers At Most N Given Digit Set
Difficulty: Hard
Pattern: Dynamic Programming ? Digit DP with Leading-Zero & Tight-Bound States

Time Complexity: O(log10(n) * len(digits))
Space Complexity: O(log10(n))
"""

from functools import lru_cache
from typing import List


class Solution:
    def atMostNGivenDigitSet(self, digits: List[str], n: int) -> int:
        bound = list(map(int, str(n)))
        allowed = sorted(int(d) for d in digits)
        length = len(bound)

        @lru_cache(maxsize=None)
        def dp(pos: int, tight: bool, started: bool) -> int:
            if pos == length:
                return 1 if started else 0

            upper = bound[pos] if tight else 9
            total = 0

            # Option 1: Remain in leading-zero state for shorter numbers
            if not started:
                total += dp(pos + 1, False, False)

            # Option 2: Place an allowed non-zero digit
            for d in allowed:
                if d > upper:
                    break
                total += dp(pos + 1, tight and (d == upper), True)

            return total

        return dp(0, True, False)
