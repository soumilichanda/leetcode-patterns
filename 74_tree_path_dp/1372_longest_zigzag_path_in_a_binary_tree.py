"""
LeetCode 1372: Longest ZigZag Path in a Binary Tree
Difficulty: Medium
Pattern: Cluster 74 — Tree Path DP (Directional State DFS)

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
    def longestZigZag(self, root: Optional[TreeNode]) -> int:
        self.max_len = 0

        def dfs(node: Optional[TreeNode], go_left: bool, steps: int) -> None:
            if not node:
                return
            self.max_len = max(self.max_len, steps)
            if go_left:
                dfs(node.left, False, steps + 1)
                dfs(node.right, True, 1)
            else:
                dfs(node.right, True, steps + 1)
                dfs(node.left, False, 1)

        dfs(root, True, 0)
        dfs(root, False, 0)
        return self.max_len


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestZigZag(TreeNode(1)) == 0
    tree = TreeNode(
        1,
        None,
        TreeNode(
            1,
            TreeNode(1),
            TreeNode(1, TreeNode(1, None, TreeNode(1, None, TreeNode(1))), TreeNode(1)),
        ),
    )
    assert sol.longestZigZag(tree) == 3
    print("LC 1372 verified successfully!")
