"""
Whether the array can be split into pairs each summing to a multiple of k.
Approach: remainders must pair up: r with k-r, and remainder 0 with itself.
Time: O(n). Space: O(k).
"""
from collections import Counter
from typing import List


class Solution:
    def canArrange(self, arr: List[int], k: int) -> bool:
        count = Counter(x % k for x in arr)
        if count[0] % 2:
            return False
        return all(count[r] == count[k - r] for r in range(1, k))


if __name__ == "__main__":
    s = Solution()
    assert s.canArrange([1, 2, 3, 4, 5, 10, 6, 7, 8, 9], 5) is True
    assert s.canArrange([1, 2, 3, 4, 5, 6], 7) is True
    assert s.canArrange([1, 2, 3, 4, 5, 6], 10) is False
    print("OK")
