"""
Largest value whose frequency equals itself, or -1.
Approach: count frequencies and take the max qualifying value.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def findLucky(self, arr: List[int]) -> int:
        lucky = [x for x, c in Counter(arr).items() if x == c]
        return max(lucky) if lucky else -1


if __name__ == "__main__":
    s = Solution()
    assert s.findLucky([2, 2, 3, 4]) == 2
    assert s.findLucky([1, 2, 2, 3, 3, 3]) == 3
    assert s.findLucky([2, 2, 2, 3, 3]) == -1
    print("OK")
