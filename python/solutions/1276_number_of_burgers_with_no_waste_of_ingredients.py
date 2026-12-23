"""
Jumbo burgers use 4 tomato slices and 1 cheese, small use 2 tomato and
1 cheese. Given totals, return [jumbo, small] using everything, or [].
Approach: solve the two equations: jumbo = (tomato - 2*cheese)/2 and
small = cheese - jumbo, then check integrality and non-negativity.
Time: O(1). Space: O(1).
"""
from typing import List


class Solution:
    def numOfBurgers(self, tomatoSlices: int, cheeseSlices: int) -> List[int]:
        if tomatoSlices % 2:
            return []
        jumbo = tomatoSlices // 2 - cheeseSlices
        small = cheeseSlices - jumbo
        if jumbo < 0 or small < 0:
            return []
        return [jumbo, small]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numOfBurgers(16, 7) == [1, 6]
    assert sol.numOfBurgers(17, 4) == []
    assert sol.numOfBurgers(4, 17) == []
    assert sol.numOfBurgers(0, 0) == [0, 0]
    assert sol.numOfBurgers(2, 1) == [0, 1]
    print("OK")
