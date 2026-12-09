"""
LeetCode 2263: Make Array Non-decreasing or Non-increasing
Difficulty: Hard
Pattern: Dynamic Programming ? Slope Trick (Convex Piecewise-Linear Breakpoints)

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

import heapq
from typing import List


class Solution:
    def _min_cost_non_decreasing(self, nums: List[int]) -> int:
        # Max-heap (stored as negated values) holding slope-change breakpoints
        max_heap: List[int] = []
        min_cost = 0

        for val in nums:
            # Adding |val - x| creates a V-shaped penalty with slope change +2 at val
            heapq.heappush(max_heap, -val)
            heapq.heappush(max_heap, -val)

            # Taking prefix minimum truncates positive-slope segments to the right
            # of the optimal flat plateau, popping the rightmost breakpoint
            rightmost_breakpoint = -heapq.heappop(max_heap)
            min_cost += rightmost_breakpoint - val

        return min_cost

    def convertArray(self, nums: List[int]) -> int:
        if len(nums) <= 1:
            return 0
        non_decreasing_cost = self._min_cost_non_decreasing(nums)
        non_increasing_cost = self._min_cost_non_decreasing(nums[::-1])
        return min(non_decreasing_cost, non_increasing_cost)
