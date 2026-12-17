"""
LeetCode 2858: Minimum Edge Reversals So Every Node Is Reachable
Difficulty: Hard
Pattern: Cluster 72 — Tree Rerooting DP (Weighted Edge Flip)

Time Complexity: O(n)
Space Complexity: O(n)
"""

from typing import List, Tuple


class Solution:
    def minEdgeReversals(self, n: int, edges: List[List[int]]) -> List[int]:
        adj: List[List[Tuple[int, int]]] = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append((v, 0))  # original direction u -> v costs 0 from u
            adj[v].append((u, 1))  # reversed direction v -> u costs 1 from v

        ans = [0] * n
        parent = [-1] * n
        order: List[int] = []

        # Pass 1: iterative DFS from node 0
        stack = [0]
        visited = [False] * n
        visited[0] = True
        base_reversals = 0

        while stack:
            node = stack.pop()
            order.append(node)
            for nxt, cost in adj[node]:
                if not visited[nxt]:
                    visited[nxt] = True
                    parent[nxt] = node
                    base_reversals += cost
                    stack.append(nxt)

        ans[0] = base_reversals

        # Pass 2: reroot in topological order
        for node in order:
            for nxt, cost in adj[node]:
                if nxt == parent[node]:
                    continue
                # cost == 0 (node -> nxt): becomes +1 reversal when rooted at nxt
                # cost == 1 (nxt -> node): becomes -1 reversal when rooted at nxt
                ans[nxt] = ans[node] + (1 if cost == 0 else -1)

        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.minEdgeReversals(4, [[2, 0], [2, 1], [1, 3]]) == [1, 1, 0, 2]
    assert sol.minEdgeReversals(3, [[1, 2], [2, 0]]) == [2, 0, 1]
    print("LC 2858 verified successfully!")
