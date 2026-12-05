"""
LeetCode 1687: Delivering Boxes from Storage to Ports
Difficulty: Hard
Pattern: Cluster 63 — Sliding-Window Monotonic Deque DP Optimization

Time Complexity: O(n)
Space Complexity: O(n)
"""

from collections import deque
from typing import Deque, List


class Solution:
    def boxDelivering(
        self,
        boxes: List[List[int]],
        portsCount: int,
        maxBoxes: int,
        maxWeight: int,
    ) -> int:
        n = len(boxes)
        prefix_weight = [0] * (n + 1)
        port_changes = [0] * (n + 1)

        for i in range(n):
            prefix_weight[i + 1] = prefix_weight[i] + boxes[i][1]
            if i > 0:
                port_changes[i + 1] = port_changes[i] + (
                    1 if boxes[i][0] != boxes[i - 1][0] else 0
                )

        dp = [0] * (n + 1)
        dq: Deque[int] = deque([0])

        for i in range(1, n + 1):
            while dq and (
                i - dq[0] > maxBoxes
                or prefix_weight[i] - prefix_weight[dq[0]] > maxWeight
            ):
                dq.popleft()

            best_j = dq[0]
            dp[i] = dp[best_j] + port_changes[i] - port_changes[best_j + 1] + 2

            if i < n:
                curr_key = dp[i] - port_changes[i + 1]
                while dq and (dp[dq[-1]] - port_changes[dq[-1] + 1]) >= curr_key:
                    dq.pop()
                dq.append(i)

        return dp[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.boxDelivering([[1, 1], [2, 1], [1, 1]], 2, 3, 3) == 4
    assert (
        sol.boxDelivering([[1, 2], [3, 3], [3, 1], [3, 1], [2, 4]], 3, 3, 6) == 6
    )
    assert (
        sol.boxDelivering([[1, 4], [1, 2], [2, 1], [2, 1], [3, 2], [3, 4]], 3, 6, 7)
        == 6
    )
    print("LC 1687 verified successfully!")
