"""
LeetCode 1478: Allocate Mailboxes
Difficulty: Hard
Pattern: Cluster 61 — Dynamic Programming: Divide & Conquer DP Optimization

Invariant:
    Sort houses in non-decreasing order. The optimal single mailbox location for
    any contiguous subarray houses[l..r] is its median houses[(l + r) // 2],
    with exact distance sum computed in O(1) via prefix sums.
    Because cost(l, r) satisfies the quadrangle inequality, the optimal split point
    opt[g][i] for placing g mailboxes across the first i houses is monotonic:
        opt[g][i] <= opt[g][i + 1]
    Divide & Conquer DP exploits this monotonicity to cut time from O(k * n^2) to O(k * n log n).

Time Complexity: O(n^2 + k * n log n)
Space Complexity: O(n)
"""

from __future__ import annotations


class Solution:
    def minDistance(self, houses: list[int], k: int) -> int:
        n = len(houses)
        if k >= n:
            return 0

        houses.sort()
        prefix = [0] * (n + 1)
        for i, h in enumerate(houses):
            prefix[i + 1] = prefix[i] + h

        def range_cost(left: int, right: int) -> int:
            """Minimum total distance to 1 mailbox for sorted houses[left..right] (0-indexed)."""
            mid = (left + right) // 2
            median = houses[mid]
            left_sum = median * (mid - left + 1) - (prefix[mid + 1] - prefix[left])
            right_sum = (prefix[right + 1] - prefix[mid + 1]) - median * (right - mid)
            return left_sum + right_sum

        INF = 10**18
        prev_dp = [INF] * (n + 1)
        prev_dp[0] = 0
        for i in range(1, n + 1):
            prev_dp[i] = range_cost(0, i - 1)

        for _ in range(2, k + 1):
            curr_dp = [INF] * (n + 1)
            curr_dp[0] = 0

            def compute(i_left: int, i_right: int, opt_left: int, opt_right: int) -> None:
                if i_left > i_right:
                    return
                mid_i = (i_left + i_right) // 2
                best_val = INF
                best_split = opt_left
                upper = min(mid_i - 1, opt_right)
                for split in range(opt_left, upper + 1):
                    cand = prev_dp[split] + range_cost(split, mid_i - 1)
                    if cand < best_val:
                        best_val = cand
                        best_split = split
                curr_dp[mid_i] = best_val
                compute(i_left, mid_i - 1, opt_left, best_split)
                compute(mid_i + 1, i_right, best_split, opt_right)

            compute(1, n, 0, n - 1)
            prev_dp = curr_dp

        return prev_dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDistance([1, 4, 8, 10, 20], 3) == 5
    assert sol.minDistance([2, 3, 5, 12, 18], 2) == 9
    print("LC 1478 (Divide & Conquer DP) verified successfully!")
