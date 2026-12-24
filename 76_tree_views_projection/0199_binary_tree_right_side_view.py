"""
LeetCode 199: Binary Tree Right Side View
Difficulty: Medium
Pattern: Cluster 76 — Binary Tree Views & Coordinate Projection (BFS Level Snapshot)

Time Complexity: O(n)
Space Complexity: O(w) where w is the maximum width of the tree
"""

from collections import deque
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
    def rightSideView(self, root: Optional[TreeNode]) -> list[int]:
        if not root:
            return []

        view: list[int] = []
        queue: deque[TreeNode] = deque([root])

        while queue:
            level_size = len(queue)
            for idx in range(level_size):
                node = queue.popleft()
                if idx == level_size - 1:
                    view.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return view


if __name__ == "__main__":
    sol = Solution()
    root = TreeNode(
        1,
        TreeNode(2, None, TreeNode(5)),
        TreeNode(3, None, TreeNode(4)),
    )
    assert sol.rightSideView(root) == [1, 3, 4]
    print("LC 199 verified successfully!")
