"""
Min and max moves to make three stones consecutive; an endpoint stone moves to an unoccupied spot between the others.
Approach: sort positions; max is total empty gaps, min depends on gap sizes.
Time: O(1). Space: O(1).
"""
from typing import List


class Solution:
    def numMovesStones(self, a: int, b: int, c: int) -> List[int]:
        x, y, z = sorted((a, b, c))
        if z - x == 2:
            return [0, 0]
        min_moves = 1 if min(y - x, z - y) <= 2 else 2
        return [min_moves, z - x - 2]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numMovesStones(1, 2, 5) == [1, 2]
    assert sol.numMovesStones(4, 3, 2) == [0, 0]
    assert sol.numMovesStones(3, 5, 1) == [1, 2]
    print("OK")
