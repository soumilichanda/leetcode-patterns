"""
LeetCode 834: Sum of Distances in Tree
Difficulty: Hard
Pattern: Dynamic Programming ? Two-Pass Tree Rerooting & Subtree Distance Accumulation

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List


class Solution:
    def sumOfDistancesInTree(self, n: int, edges: List[List[int]]) -> List[int]:
        if n <= 1:
            return [0] * n

        adj: List[List[int]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        subtree_size = [1] * n
        ans = [0] * n

        def post_order(node: int, parent: int) -> None:
            for child in adj[node]:
                if child == parent:
                    continue
                post_order(child, node)
                subtree_size[node] += subtree_size[child]
                ans[node] += ans[child] + subtree_size[child]

        def pre_order(node: int, parent: int) -> None:
            for child in adj[node]:
                if child == parent:
                    continue
                ans[child] = ans[node] - subtree_size[child] + (n - subtree_size[child])
                pre_order(child, node)

        post_order(0, -1)
        pre_order(0, -1)
        return ans
