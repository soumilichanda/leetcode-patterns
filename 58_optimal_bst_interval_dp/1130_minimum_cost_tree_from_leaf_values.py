"""
LeetCode 1130: Minimum Cost Tree From Leaf Values
Difficulty: Medium
Pattern: Cluster 58 — Optimal BST & Weighted Interval Partitioning (Monotonic Stack Reduction)

Invariant:
    Any tree construction merges adjacent leaf subtrees [i..k] and [k+1..j] with
    internal node cost max(arr[i..k]) * max(arr[k+1..j]).
    Maintaining a monotonically decreasing stack with a +inf sentinel eliminates
    each valley leaf `mid` by multiplying it with min(stack[-1], current_leaf),
    achieving the exact optimal interval partition in linear time.

Time Complexity: O(n)
Space Complexity: O(n)
"""


class Solution:
    def mctFromLeafValues(self, arr: list[int]) -> int:
        total_cost = 0
        stack = [float("inf")]

        for leaf in arr:
            while stack[-1] <= leaf:
                mid = stack.pop()
                total_cost += mid * min(stack[-1], leaf)
            stack.append(leaf)

        while len(stack) > 2:
            total_cost += stack.pop() * stack[-1]

        return int(total_cost)


if __name__ == "__main__":
    sol = Solution()
    assert sol.mctFromLeafValues([6, 2, 4]) == 32
    assert sol.mctFromLeafValues([4, 11]) == 44
    print("LC 1130 verified successfully!")
