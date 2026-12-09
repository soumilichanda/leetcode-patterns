"""
LeetCode 3077: Maximum Strength of K Disjoint Subarrays
Difficulty: Hard
Pattern: Dynamic Programming ? K-Partition Subarray Envelope Optimization

Time Complexity: O(k * n)
Space Complexity: O(n)
"""

from typing import List


class Solution:
    def maximumStrength(self, nums: List[int], k: int) -> int:
        n = len(nums)
        neg_inf = -(10**30)

        # prev_dp[i]: max strength using (j - 1) disjoint subarrays within prefix nums[:i]
        prev_dp = [0] * (n + 1)

        for j in range(1, k + 1):
            weight = (k - j + 1) if (j % 2 == 1) else -(k - j + 1)
            curr_dp = [neg_inf] * (n + 1)
            best_ending_here = neg_inf

            for i in range(j, n + 1):
                val = nums[i - 1] * weight
                best_ending_here = max(best_ending_here, prev_dp[i - 1]) + val
                curr_dp[i] = max(curr_dp[i - 1], best_ending_here)

            prev_dp = curr_dp

        return prev_dp[n]
