"""
LeetCode 105: Construct Binary Tree from Preorder and Inorder Traversal
Difficulty: Medium
Pattern: Cluster 75 — Binary Tree Serialization & Reconstruction (Index Map Divide-and-Conquer)

Time Complexity: O(n)
Space Complexity: O(n)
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
    def buildTree(self, preorder: list[int], inorder: list[int]) -> Optional[TreeNode]:
        inorder_idx = {val: idx for idx, val in enumerate(inorder)}
        self._pre_idx = 0

        def build(left: int, right: int) -> Optional[TreeNode]:
            if left > right:
                return None
            root_val = preorder[self._pre_idx]
            self._pre_idx += 1

            root = TreeNode(root_val)
            mid = inorder_idx[root_val]
            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(inorder) - 1)


if __name__ == "__main__":
    sol = Solution()
    tree = sol.buildTree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert tree is not None and tree.val == 3
    assert tree.left is not None and tree.left.val == 9
    assert tree.right is not None and tree.right.val == 20
    print("LC 105 verified successfully!")
