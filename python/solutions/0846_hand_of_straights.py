"""
Can the hand be rearranged into groups of groupSize consecutive cards?
Approach: count cards; repeatedly take the smallest remaining card and
consume a consecutive run starting there.
Time: O(n log n). Space: O(n).
"""
from typing import List
from collections import Counter


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        if len(hand) % groupSize:
            return False
        cnt = Counter(hand)
        for x in sorted(cnt):
            need = cnt[x]
            if need:
                for y in range(x, x + groupSize):
                    if cnt[y] < need:
                        return False
                    cnt[y] -= need
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.isNStraightHand([1,2,3,6,2,3,4,7,8], 3) is True
    assert s.isNStraightHand([1,2,3,4,5], 4) is False
    print("OK")
