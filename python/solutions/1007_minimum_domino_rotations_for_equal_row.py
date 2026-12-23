"""
Fewest rotations so all top faces (or all bottom faces) are equal, or -1.
Approach: only the first domino's two values can win; count rotations needed for each.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def minDominoRotations(self, tops: List[int], bottoms: List[int]) -> int:
        def rotations(target):
            top_flips = bottom_flips = 0
            for t, b in zip(tops, bottoms):
                if t != target and b != target:
                    return float('inf')
                top_flips += t != target
                bottom_flips += b != target
            return min(top_flips, bottom_flips)

        ans = min(rotations(tops[0]), rotations(bottoms[0]))
        return ans if ans != float('inf') else -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.minDominoRotations([2, 1, 2, 4, 2, 2], [5, 2, 6, 2, 3, 2]) == 2
    assert sol.minDominoRotations([3, 5, 1, 2, 3], [3, 6, 3, 3, 4]) == -1
    print("OK")
