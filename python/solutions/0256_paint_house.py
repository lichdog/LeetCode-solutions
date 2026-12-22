"""
Cheapest way to paint a row of houses in one of three colours so
that no two neighbours share a colour.
Approach: dynamic programming keeping, per colour, the cheapest
cost up to the current house ending in that colour.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minCost(self, costs: List[List[int]]) -> int:
        prev = [0, 0, 0]
        for row in costs:
            prev = [row[c] + min(prev[other] for other in range(3)
                                 if other != c)
                    for c in range(3)]
        return min(prev)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minCost([[17, 2, 17], [16, 16, 5], [14, 3, 19]]) == 10
    assert sol.minCost([[7, 6, 2]]) == 2
    print("OK")
