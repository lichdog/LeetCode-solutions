"""
Are there two equal values at indices at most k apart?
Approach: remember each value's most recent index; compare distances.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        last = {}
        for i, x in enumerate(nums):
            if x in last and i - last[x] <= k:
                return True
            last[x] = i
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.containsNearbyDuplicate([1, 2, 3, 1], 3) is True
    assert sol.containsNearbyDuplicate([1, 0, 1, 1], 1) is True
    assert sol.containsNearbyDuplicate([1, 2, 3, 1, 2, 3], 2) is False
    print("OK")
