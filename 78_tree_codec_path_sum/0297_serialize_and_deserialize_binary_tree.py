"""
LeetCode 297: Serialize and Deserialize Binary Tree
Difficulty: Hard
Pattern: Cluster 78 — Binary Tree Codec (Preorder DFS with Null Sentinels)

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


class Codec:
    NULL_MARKER = "#"
    SEP = ","

    def serialize(self, root: Optional[TreeNode]) -> str:
        """Encodes a binary tree to a single comma-separated preorder string."""
        tokens: list[str] = []

        def dfs(node: Optional[TreeNode]) -> None:
            if node is None:
                tokens.append(self.NULL_MARKER)
                return
            tokens.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return self.SEP.join(tokens)

    def deserialize(self, data: str) -> Optional[TreeNode]:
        """Decodes your encoded preorder string back to a binary tree."""
        if not data:
            return None
        tokens = iter(data.split(self.SEP))

        def dfs() -> Optional[TreeNode]:
            val = next(tokens)
            if val == self.NULL_MARKER:
                return None
            node = TreeNode(int(val))
            node.left = dfs()
            node.right = dfs()
            return node

        return dfs()


if __name__ == "__main__":
    root = TreeNode(1, TreeNode(2), TreeNode(3, TreeNode(4), TreeNode(5)))
    codec = Codec()
    encoded = codec.serialize(root)
    decoded = codec.deserialize(encoded)
    assert codec.serialize(decoded) == encoded
    print("LC 297 verified:", encoded)
