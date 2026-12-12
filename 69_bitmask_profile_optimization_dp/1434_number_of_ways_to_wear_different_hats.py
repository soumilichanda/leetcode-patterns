"""
LeetCode 1434: Number of Ways to Wear Different Hats to Each Other
Difficulty: Hard
Pattern: Cluster 69 — Domain-Inverted Object-to-Person Bitmask DP

Time Complexity: O(H * 2^N + P * 2^N) where H = 40 hats, N <= 10 people
Space Complexity: O(2^N)
"""

from typing import List


class Solution:
    def numberWays(self, hats: List[List[int]]) -> int:
        MOD = 1_000_000_007
        n = len(hats)
        max_hat = max((max(pref) for pref in hats if pref), default=0)

        hat_to_people: List[List[int]] = [[] for _ in range(max_hat + 1)]
        for person_idx, pref_list in enumerate(hats):
            for h in pref_list:
                hat_to_people[h].append(person_idx)

        full_mask = (1 << n) - 1
        dp = [0] * (1 << n)
        dp[0] = 1

        for h in range(1, max_hat + 1):
            if not hat_to_people[h]:
                continue
            # Iterate masks in descending order so hat h is assigned to at most one person
            for mask in range(full_mask, -1, -1):
                ways = dp[mask]
                if ways == 0:
                    continue
                for person in hat_to_people[h]:
                    if (mask & (1 << person)) == 0:
                        next_mask = mask | (1 << person)
                        dp[next_mask] = (dp[next_mask] + ways) % MOD

        return dp[full_mask]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numberWays([[3, 4], [4, 5], [5]]) == 1
    assert sol.numberWays([[3, 5, 1], [3, 5]]) == 4
    assert sol.numberWays([[1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4], [1, 2, 3, 4]]) == 24
    print("LC 1434 verified successfully!")
