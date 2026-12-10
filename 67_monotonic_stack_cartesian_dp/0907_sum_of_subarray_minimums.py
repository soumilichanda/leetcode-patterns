"""
LeetCode 907: Sum of Subarray Minimums
Difficulty: Medium
Pattern: Dynamic Programming ? Monotonic Stack & Cartesian Tree Contribution DP

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        total = 0
        # Monotonic strictly increasing stack of indices
        stack: List[int] = []

        for right in range(n + 1):
            curr_val = arr[right] if right < n else 0
            while stack and arr[stack[-1]] >= curr_val:
                mid = stack.pop()
                left = stack[-1] if stack else -1
                count = (mid - left) * (right - mid)
                total = (total + arr[mid] * count) % MOD
            stack.append(right)

        return total
