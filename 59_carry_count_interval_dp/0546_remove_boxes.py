"""
LeetCode 546: Remove Boxes
Difficulty: Hard
Pattern: Cluster 59 — 3D Carry-Count & Interval Partition DP

Invariant:
    Run-length encode contiguous identical boxes into (color, count) blocks.
    dp(l, r, k) = maximum points from blocks[l..r] given `k` extra boxes of
    color[r] carried immediately to the right of block `r`.
    Transition 1: Pop block `r` together with the `k` carried boxes:
        dp(l, r - 1, 0) + (k + count[r])^2
    Transition 2: Clear inner sub-interval [i + 1 .. r - 1] so block `i` (where
    color[i] == color[r]) merges with block `r` and its `k` carried boxes:
        max_{l <= i < r, color[i] == color[r]} (dp(l, i, k + count[r]) + dp(i + 1, r - 1, 0))

Time Complexity: O(n^4)
Space Complexity: O(n^3)
"""

from functools import lru_cache


class Solution:
    def removeBoxes(self, boxes: list[int]) -> int:
        if not boxes:
            return 0

        colors: list[int] = []
        counts: list[int] = []
        for b in boxes:
            if colors and colors[-1] == b:
                counts[-1] += 1
            else:
                colors.append(b)
                counts.append(1)

        @lru_cache(maxsize=None)
        def dp(left: int, right: int, carry: int) -> int:
            if left > right:
                return 0

            total_right = carry + counts[right]
            best = dp(left, right - 1, 0) + total_right * total_right

            target_color = colors[right]
            for mid in range(left, right):
                if colors[mid] == target_color:
                    candidate = dp(left, mid, total_right) + dp(mid + 1, right - 1, 0)
                    if candidate > best:
                        best = candidate

            return best

        return dp(0, len(colors) - 1, 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeBoxes([1, 3, 2, 2, 2, 3, 4, 3, 1]) == 23
    assert sol.removeBoxes([1, 1, 1]) == 9
    assert sol.removeBoxes([1]) == 1
    print("LC 546 verified successfully!")
