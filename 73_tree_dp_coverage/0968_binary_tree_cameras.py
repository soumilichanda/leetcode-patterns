"""
LeetCode 968: Binary Tree Cameras
Difficulty: Hard
Pattern: Cluster 73 — Tree DP (3-State Post-Order Greedy Coverage)

Time Complexity: O(n)
Space Complexity: O(h) where h is the tree height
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
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        # States: 0 = needs camera, 1 = covered (no camera), 2 = has camera
        self.cameras = 0

        def dfs(node: Optional[TreeNode]) -> int:
            if not node:
                return 1  # Null nodes are treated as already covered

            left = dfs(node.left)
            right = dfs(node.right)

            if left == 0 or right == 0:
                self.cameras += 1
                return 2
            if left == 2 or right == 2:
                return 1
            return 0

        if dfs(root) == 0:
            self.cameras += 1

        return self.cameras


if __name__ == "__main__":
    sol = Solution()
    t1 = TreeNode(0, TreeNode(0, TreeNode(0), TreeNode(0)))
    assert sol.minCameraCover(t1) == 1
    t2 = TreeNode(0, TreeNode(0, TreeNode(0, TreeNode(0, None, TreeNode(0)))))
    assert sol.minCameraCover(t2) == 2
    print("LC 968 verified successfully!")
