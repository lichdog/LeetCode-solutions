"""
Whether some element is exactly double another (at a different index).
Approach: one pass with a set, checking 2x and x/2 for even x.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def checkIfExist(self, arr: List[int]) -> bool:
        seen = set()
        for x in arr:
            if 2 * x in seen or (x % 2 == 0 and x // 2 in seen):
                return True
            seen.add(x)
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.checkIfExist([10, 2, 5, 3]) is True
    assert s.checkIfExist([3, 1, 7, 11]) is False
    assert s.checkIfExist([-2, 0, 10, -19, 4, 6, -8]) is False
    print("OK")
