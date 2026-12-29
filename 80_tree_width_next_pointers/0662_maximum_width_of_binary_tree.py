"""
LeetCode 662: Maximum Width of Binary Tree
Difficulty: Medium
Pattern: Cluster 80 — Binary Tree Width & Next-Right Level Pointers (Normalized BFS Indexing)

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
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if not root:
            return 0

        max_width = 0
        queue: deque[tuple[TreeNode, int]] = deque([(root, 0)])

        while queue:
            level_len = len(queue)
            _, level_start = queue[0]
            first_idx = 0
            last_idx = 0

            for i in range(level_len):
                node, idx = queue.popleft()
                norm_idx = idx - level_start

                if i == 0:
                    first_idx = norm_idx
                if i == level_len - 1:
                    last_idx = norm_idx

                if node.left:
                    queue.append((node.left, 2 * norm_idx))
                if node.right:
                    queue.append((node.right, 2 * norm_idx + 1))

            max_width = max(max_width, last_idx - first_idx + 1)

        return max_width
