"""
LeetCode 987: Vertical Order Traversal of a Binary Tree
Difficulty: Hard
Pattern: Cluster 76 — Binary Tree Views & Coordinate Projection (Column/Row Sort)

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from collections import defaultdict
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
    def verticalTraversal(self, root: Optional[TreeNode]) -> list[list[int]]:
        if not root:
            return []

        columns: dict[int, list[tuple[int, int]]] = defaultdict(list)

        def dfs(node: Optional[TreeNode], row: int, col: int) -> None:
            if not node:
                return
            columns[col].append((row, node.val))
            dfs(node.left, row + 1, col - 1)
            dfs(node.right, row + 1, col + 1)

        dfs(root, 0, 0)

        return [
            [val for _, val in sorted(columns[col])]
            for col in sorted(columns.keys())
        ]


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert sol.verticalTraversal(root) == [[9], [3, 15], [20], [7]]
    print("LC 987 verified successfully!")
