"""
LeetCode 813: Largest Sum of Averages
Difficulty: Medium
Pattern: Cluster 61 — Dynamic Programming: Divide & Conquer DP Optimization

Invariant:
    Partition nums into at most k contiguous non-empty subarrays maximizing:
        sum_{m=1..g} average(subarray_m)
    Using prefix sums, avg(l, r) = (prefix[r] - prefix[l]) / (r - l) in O(1).
    For g groups over prefix length i, the optimal last split point opt[g][i]
    is monotonically non-decreasing in i, enabling Divide & Conquer DP in O(k * n log n).

Time Complexity: O(k * n log n)
Space Complexity: O(n)
"""

from __future__ import annotations


class Solution:
    def largestSumOfAverages(self, nums: list[int], k: int) -> float:
        n = len(nums)
        prefix = [0.0] * (n + 1)
        for i, val in enumerate(nums):
            prefix[i + 1] = prefix[i] + val

        def avg(left: int, right: int) -> float:
            return (prefix[right] - prefix[left]) / (right - left)

        NEG_INF = float("-inf")
        prev_dp = [NEG_INF] * (n + 1)
        for i in range(1, n + 1):
            prev_dp[i] = avg(0, i)

        best_overall = prev_dp[n]

        for _ in range(2, k + 1):
            curr_dp = [NEG_INF] * (n + 1)

            def compute(i_left: int, i_right: int, opt_left: int, opt_right: int) -> None:
                if i_left > i_right:
                    return
                mid_i = (i_left + i_right) // 2
                best_val = NEG_INF
                best_split = opt_left
                upper = min(mid_i - 1, opt_right)
                for split in range(opt_left, upper + 1):
                    if prev_dp[split] == NEG_INF:
                        continue
                    cand = prev_dp[split] + avg(split, mid_i)
                    if cand > best_val:
                        best_val = cand
                        best_split = split
                curr_dp[mid_i] = best_val
                compute(i_left, mid_i - 1, opt_left, best_split)
                compute(mid_i + 1, i_right, best_split, opt_right)

            compute(1, n, 1, n - 1)
            prev_dp = curr_dp
            if prev_dp[n] > best_overall:
                best_overall = prev_dp[n]

        return best_overall


if __name__ == "__main__":
    sol = Solution()
    assert abs(sol.largestSumOfAverages([9, 1, 2, 3, 9], 3) - 20.0) < 1e-6
    assert abs(sol.largestSumOfAverages([1, 2, 3, 4, 5, 6, 7], 4) - 20.5) < 1e-6
    print("LC 813 (Divide & Conquer DP) verified successfully!")
