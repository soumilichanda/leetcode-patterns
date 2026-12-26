"""
LeetCode 124: Binary Tree Maximum Path Sum
Difficulty: Hard
Pattern: Cluster 78 — Global Path Sum DP (Post-Order Branch-Gain Clamping)

Time Complexity: O(n)
Space Complexity: O(h) where h is tree height
"""

from typing import Optional


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        if root is None:
            return 0

        best = root.val

        def max_gain(node: Optional[TreeNode]) -> int:
            nonlocal best
            if node is None:
                return 0

            left_gain = max(max_gain(node.left), 0)
            right_gain = max(max_gain(node.right), 0)

            # Evaluate path splitting through current node
            best = max(best, node.val + left_gain + right_gain)

            # Return best single-branch contribution to parent
            return node.val + max(left_gain, right_gain)

        max_gain(root)
        return best


if __name__ == "__main__":
    root = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    sol = Solution()
    assert sol.maxPathSum(root) == 42
    print("LC 124 verified: 42")
