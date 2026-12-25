"""
LeetCode 236: Lowest Common Ancestor of a Binary Tree
Difficulty: Medium
Pattern: Cluster 77 — Binary Tree LCA (Post-Order Subtree Bubbling)

Time Complexity: O(n)
Space Complexity: O(h) where h is tree height
"""

from typing import Optional


class TreeNode:
    def __init__(self, x: int):
        self.val = x
        self.left: Optional["TreeNode"] = None
        self.right: Optional["TreeNode"] = None


class Solution:
    def lowestCommonAncestor(
        self, root: Optional[TreeNode], p: TreeNode, q: TreeNode
    ) -> Optional[TreeNode]:
        if root is None or root is p or root is q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        if left is not None and right is not None:
            return root
        return left if left is not None else right


if __name__ == "__main__":
    n3, n5, n1 = TreeNode(3), TreeNode(5), TreeNode(1)
    n6, n2, n0, n8 = TreeNode(6), TreeNode(2), TreeNode(0), TreeNode(8)
    n7, n4 = TreeNode(7), TreeNode(4)
    n3.left, n3.right = n5, n1
    n5.left, n5.right = n6, n2
    n1.left, n1.right = n0, n8
    n2.left, n2.right = n7, n4

    sol = Solution()
    assert sol.lowestCommonAncestor(n3, n5, n1) is n3
    assert sol.lowestCommonAncestor(n3, n5, n4) is n5
    print("LC 236 verified successfully!")
