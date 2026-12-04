"""
LeetCode 1335: Minimum Difficulty of a Job Schedule
Difficulty: Hard
Pattern: Cluster 62 — Monotonic Stack DP Transition Optimization

Time Complexity: O(d * n)
Space Complexity: O(n)
"""

from typing import List


class Solution:
    def minDifficulty(self, jobDifficulty: List[int], d: int) -> int:
        n = len(jobDifficulty)
        if n < d:
            return -1

        inf = float("inf")
        dp_prev = [inf] * n
        curr_max = 0
        for i in range(n):
            curr_max = max(curr_max, jobDifficulty[i])
            dp_prev[i] = curr_max

        for day in range(1, d):
            dp_curr = [inf] * n
            stack: List[int] = []
            for i in range(day, n):
                best_prev = dp_prev[i - 1]
                while stack and jobDifficulty[stack[-1]] <= jobDifficulty[i]:
                    j = stack.pop()
                    best_prev = min(best_prev, dp_curr[j] - jobDifficulty[j])

                dp_curr[i] = best_prev + jobDifficulty[i]
                if stack:
                    dp_curr[i] = min(dp_curr[i], dp_curr[stack[-1]])
                stack.append(i)

            dp_prev = dp_curr

        return int(dp_prev[-1])


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDifficulty([6, 5, 4, 3, 2, 1], 2) == 7
    assert sol.minDifficulty([9, 9, 9], 4) == -1
    assert sol.minDifficulty([1, 1, 1], 3) == 3
    assert sol.minDifficulty([11, 111, 22, 222, 33, 333, 44, 444], 6) == 843
    print("LC 1335 verified successfully!")
