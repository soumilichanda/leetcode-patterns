"""
LeetCode 1349: Maximum Students Taking Exam
Difficulty: Hard
Pattern: Cluster 69 — Broken Profile / Row-Mask Bitmask DP

Time Complexity: O(m * 4^n) worst-case (O(m * F_n^2) over non-adjacent row masks, n <= 8)
Space Complexity: O(2^n)
"""

from typing import Dict, List


class Solution:
    def maxStudents(self, seats: List[List[str]]) -> int:
        if not seats or not seats[0]:
            return 0

        m, n = len(seats), len(seats[0])
        valid_rows: List[int] = []
        for row in seats:
            mask = 0
            for c, ch in enumerate(row):
                if ch == ".":
                    mask |= 1 << c
            valid_rows.append(mask)

        dp: Dict[int, int] = {0: 0}

        for r in range(m):
            next_dp: Dict[int, int] = {}
            valid_mask = valid_rows[r]

            # Iterate over all submasks of valid_mask
            curr = valid_mask
            while True:
                # No two students sitting adjacent horizontally in the same row
                if (curr & (curr >> 1)) == 0:
                    student_cnt = curr.bit_count()
                    best_prev = -1
                    for prev, prev_cnt in dp.items():
                        # No diagonal upper-left or upper-right visibility
                        if (curr & (prev >> 1)) == 0 and (curr & (prev << 1)) == 0:
                            if prev_cnt > best_prev:
                                best_prev = prev_cnt
                    if best_prev != -1:
                        next_dp[curr] = best_prev + student_cnt

                if curr == 0:
                    break
                curr = (curr - 1) & valid_mask

            dp = next_dp

        return max(dp.values(), default=0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxStudents(
        [
            ["#", ".", "#", "#", ".", "#"],
            [".", "#", "#", "#", "#", "."],
            ["#", ".", "#", "#", ".", "#"],
        ]
    ) == 4
    assert sol.maxStudents([[".", "#"], ["#", "#"], ["#", "."], ["#", "#"], [".", "#"]]) == 3
    assert sol.maxStudents(
        [
            ["#", ".", ".", ".", "#"],
            [".", "#", ".", "#", "."],
            [".", ".", "#", ".", "."],
            [".", "#", ".", "#", "."],
            ["#", ".", ".", ".", "#"],
        ]
    ) == 10
    print("LC 1349 verified successfully!")
