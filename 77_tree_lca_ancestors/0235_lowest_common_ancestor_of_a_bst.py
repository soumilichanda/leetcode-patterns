"""
LeetCode 235: Lowest Common Ancestor of a Binary Search Tree
Difficulty: Medium
Pattern: Cluster 77 — BST LCA (Iterative Split-Point Descent)

Time Complexity: O(h) where h is tree height
Space Complexity: O(1)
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
        curr = root
        while curr is not None:
            if p.val < curr.val and q.val < curr.val:
                curr = curr.left
            elif p.val > curr.val and q.val > curr.val:
                curr = curr.right
            else:
                return curr
        return None


if __name__ == "__main__":
    n6, n2, n8 = TreeNode(6), TreeNode(2), TreeNode(8)
    n0, n4, n7, n9 = TreeNode(0), TreeNode(4), TreeNode(7), TreeNode(9)
    n3, n5 = TreeNode(3), TreeNode(5)
    n6.left, n6.right = n2, n8
    n2.left, n2.right = n0, n4
    n8.left, n8.right = n7, n9
    n4.left, n4.right = n3, n5

    sol = Solution()
    assert sol.lowestCommonAncestor(n6, n2, n8) is n6
    assert sol.lowestCommonAncestor(n6, n2, n4) is n2
    print("LC 235 verified successfully!")
