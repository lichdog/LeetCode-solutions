"""
Chips sit at given positions; moving a chip two steps is free and one
step costs 1. Minimum cost to gather all chips on one position.
Approach: parity is all that matters: chips on even positions can gather
free, likewise odd, so pay for moving the smaller parity group by one.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minCostToMoveChips(self, position: List[int]) -> int:
        odd = sum(p % 2 for p in position)
        return min(odd, len(position) - odd)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minCostToMoveChips([1, 2, 3]) == 1
    assert sol.minCostToMoveChips([2, 2, 2, 3, 3]) == 2
    assert sol.minCostToMoveChips([1, 1000000000]) == 1
    print("OK")
