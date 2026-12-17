"""
LeetCode 2581: Count Number of Possible Root Nodes
Difficulty: Hard
Pattern: Cluster 72 — Tree Rerooting DP (Bidirectional Guess Flip)

Time Complexity: O(n + |guesses|)
Space Complexity: O(n + |guesses|)
"""

from collections import defaultdict
from typing import List, Set, Tuple


class Solution:
    def rootCount(
        self, edges: List[List[int]], guesses: List[List[int]], k: int
    ) -> int:
        adj: defaultdict[int, List[int]] = defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        guess_set: Set[Tuple[int, int]] = {(u, v) for u, v in guesses}
        base_score = 0

        # Pass 1: iterative DFS rooted at 0 to compute base correct guesses
        stack = [(0, -1)]
        order = []
        parent = {0: -1}
        while stack:
            node, par = stack.pop()
            order.append(node)
            for nxt in adj[node]:
                if nxt == par:
                    continue
                parent[nxt] = node
                if (node, nxt) in guess_set:
                    base_score += 1
                stack.append((nxt, node))

        # Pass 2: reroot from parent to child in topological order
        scores = {0: base_score}
        valid_roots = 0
        for node in order:
            curr_score = scores[node]
            if curr_score >= k:
                valid_roots += 1
            for nxt in adj[node]:
                if nxt == parent[node]:
                    continue
                delta = 0
                if (node, nxt) in guess_set:
                    delta -= 1
                if (nxt, node) in guess_set:
                    delta += 1
                scores[nxt] = curr_score + delta

        return valid_roots


if __name__ == "__main__":
    sol = Solution()
    assert (
        sol.rootCount(
            [[0, 1], [1, 2], [1, 3], [4, 2]],
            [[1, 3], [0, 1], [1, 0], [2, 4]],
            3,
        )
        == 3
    )
    assert (
        sol.rootCount(
            [[0, 1], [1, 2], [2, 3], [3, 4]],
            [[1, 0], [3, 4], [2, 1], [3, 2]],
            1,
        )
        == 5
    )
    print("LC 2581 verified successfully!")
