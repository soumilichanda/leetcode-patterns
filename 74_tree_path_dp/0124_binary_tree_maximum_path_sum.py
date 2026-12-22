"""
LeetCode 124: Binary Tree Maximum Path Sum
Difficulty: Hard
Pattern: Cluster 74 — Tree Path DP (Post-Order Subtree Gain)

Time Complexity: O(n)
Space Complexity: O(h)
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
        best = float("-inf")

        def dfs(node: Optional[TreeNode]) -> int:
            nonlocal best
            if not node:
                return 0

            left_gain = max(dfs(node.left), 0)
            right_gain = max(dfs(node.right), 0)

            best = max(best, node.val + left_gain + right_gain)
            return node.val + max(left_gain, right_gain)

        dfs(root)
        return int(best)


if __name__ == "__main__":
    sol = Solution()
    tree1 = TreeNode(1, TreeNode(2), TreeNode(3))
    assert sol.maxPathSum(tree1) == 6

    tree2 = TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert sol.maxPathSum(tree2) == 42
    print("LC 124 verified successfully!")
