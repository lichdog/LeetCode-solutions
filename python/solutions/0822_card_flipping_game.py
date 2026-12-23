"""
After flipping any cards, smallest number that can face front while
appearing on no back; 0 if impossible.
Approach: numbers on both sides of one card never qualify; take the
minimum remaining value.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def flipgame(self, fronts: List[int], backs: List[int]) -> int:
        bad = {f for f, b in zip(fronts, backs) if f == b}
        cand = [x for x in fronts + backs if x not in bad]
        return min(cand) if cand else 0


if __name__ == "__main__":
    s = Solution()
    assert s.flipgame([1,2,4,4,7], [1,3,4,1,3]) == 2
    assert s.flipgame([1], [1]) == 0
    print("OK")
