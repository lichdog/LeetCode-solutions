"""
Whether the array splits into three non-empty parts with equal sums.
Approach: total must divide by 3; greedily cut when the running sum hits the target, twice.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def canThreePartsEqualSum(self, arr: List[int]) -> bool:
        total = sum(arr)
        if total % 3:
            return False
        target, running, cuts = total // 3, 0, 0
        for i, x in enumerate(arr):
            running += x
            if running == target and i < len(arr) - 1:
                cuts += 1
                running = 0
                if cuts == 2:
                    return True
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.canThreePartsEqualSum([0, 2, 1, -6, 6, -7, 9, 1, 2, 0, 1]) is True
    assert sol.canThreePartsEqualSum([0, 2, 1, -6, 6, 7, 9, -1, 2, 0, 1]) is False
    assert sol.canThreePartsEqualSum([3, 3, 6, 5, -2, 2, 5, 1, -9, 4]) is True
    print("OK")
