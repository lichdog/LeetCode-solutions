"""
Whether two distinct indices within indexDiff of each other hold values
within valueDiff of each other.
Approach: sliding window with buckets of width valueDiff + 1; only the
same and neighbouring buckets can contain a close enough value.
Time: O(n). Space: O(indexDiff).
"""
from typing import List


class Solution:
    def containsNearbyAlmostDuplicate(self, nums: List[int], indexDiff: int,
                                      valueDiff: int) -> bool:
        if indexDiff <= 0 or valueDiff < 0:
            return False
        width = valueDiff + 1
        buckets = {}
        for i, x in enumerate(nums):
            bucket = x // width
            for b in (bucket - 1, bucket, bucket + 1):
                if b in buckets and abs(buckets[b] - x) <= valueDiff:
                    return True
            buckets[bucket] = x
            if i >= indexDiff:
                old = nums[i - indexDiff]
                del buckets[old // width]
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.containsNearbyAlmostDuplicate([1, 2, 3, 1], 3, 0) is True
    assert sol.containsNearbyAlmostDuplicate([1, 5, 9, 1, 5, 9], 2, 3) is False
    print("OK")
