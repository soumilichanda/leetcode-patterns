"""
LeetCode 337: House Robber III
Difficulty: Medium
Pattern: Cluster 73 — Tree DP (Two-State rob/skip Subtree Pairs)

Time Complexity: O(n)
Space Complexity: O(h) where h is the tree height
"""

from typing import Optional, Tuple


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
    def rob(self, root: Optional[TreeNode]) -> int:
        def dfs(node: Optional[TreeNode]) -> Tuple[int, int]:
            if not node:
                return (0, 0)

            left_rob, left_skip = dfs(node.left)
            right_rob, right_skip = dfs(node.right)

            rob_curr = node.val + left_skip + right_skip
            skip_curr = max(left_rob, left_skip) + max(right_rob, right_skip)
            return (rob_curr, skip_curr)

        return max(dfs(root))


if __name__ == "__main__":
    sol = Solution()
    t1 = TreeNode(3, TreeNode(2, None, TreeNode(3)), TreeNode(3, None, TreeNode(1)))
    assert sol.rob(t1) == 7
    t2 = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(3)), TreeNode(5, None, TreeNode(1)))
    assert sol.rob(t2) == 9
    print("LC 337 verified successfully!")
