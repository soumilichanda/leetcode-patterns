"""
LeetCode 116: Populating Next Right Pointers in Each Node
Difficulty: Medium
Pattern: Cluster 80 — Binary Tree Width & Next-Right Level Pointers (O(1) Space Stitching)

Time Complexity: O(n)
Space Complexity: O(1)
"""

from typing import Optional


class Node:
    def __init__(
        self,
        val: int = 0,
        left: Optional["Node"] = None,
        right: Optional["Node"] = None,
        next: Optional["Node"] = None,
    ):
        self.val = val
        self.left = left
        self.right = right
        self.next = next


class Solution:
    def connect(self, root: Optional[Node]) -> Optional[Node]:
        if not root:
            return None

        leftmost = root
        while leftmost.left:
            head: Optional[Node] = leftmost
            while head:
                # Connect children of the same parent
                if head.left and head.right:
                    head.left.next = head.right
                # Connect right child to next parent's left child
                if head.right and head.next and head.next.left:
                    head.right.next = head.next.left
                head = head.next
            leftmost = leftmost.left

        return root
