"""
LeetCode 1235: Maximum Profit in Job Scheduling
Difficulty: Hard
Pattern: Cluster 62 — Weighted Interval Scheduling DP (Binary Search Transition)

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from bisect import bisect_right
from typing import List


class Solution:
    def jobScheduling(
        self, startTime: List[int], endTime: List[int], profit: List[int]
    ) -> int:
        jobs = sorted(zip(endTime, startTime, profit))
        n = len(jobs)
        ends = [job[0] for job in jobs]
        dp = [0] * (n + 1)

        for i, (end, start, prof) in enumerate(jobs):
            prev_idx = bisect_right(ends, start, 0, i)
            dp[i + 1] = max(dp[i], dp[prev_idx] + prof)

        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.jobScheduling([1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]) == 120
    assert (
        sol.jobScheduling([1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60])
        == 150
    )
    assert sol.jobScheduling([1, 1, 1], [2, 3, 4], [5, 6, 4]) == 6
    print("LC 1235 verified successfully!")
