"""
Whether the array can be split into pairs (x, 2x).
Approach: count values, consume smallest absolute values first, pairing each with its double.
Time: O(n log n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def canReorderDoubled(self, arr: List[int]) -> bool:
        cnt = Counter(arr)
        for x in sorted(cnt, key=abs):
            if cnt[x] > cnt[2 * x]:
                return False
            cnt[2 * x] -= cnt[x]
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.canReorderDoubled([3, 1, 3, 6]) is False
    assert sol.canReorderDoubled([2, 1, 2, 6]) is False
    assert sol.canReorderDoubled([4, -2, 2, -4]) is True
    print("OK")
