"""
LeetCode 106: Construct Binary Tree from Inorder and Postorder Traversal
Difficulty: Medium
Pattern: Tree Construction — Reverse Postorder Cursor & Inorder Hash-Map Partitioning

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import Dict, List, Optional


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
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        if not inorder or not postorder:
            return None

        inorder_index: Dict[int, int] = {val: idx for idx, val in enumerate(inorder)}
        post_idx = len(postorder) - 1

        def helper(left: int, right: int) -> Optional[TreeNode]:
            nonlocal post_idx
            if left > right:
                return None

            root_val = postorder[post_idx]
            post_idx -= 1
            root = TreeNode(root_val)

            mid = inorder_index[root_val]
            # Build right subtree first when consuming postorder from the end
            root.right = helper(mid + 1, right)
            root.left = helper(left, mid - 1)
            return root

        return helper(0, len(inorder) - 1)
