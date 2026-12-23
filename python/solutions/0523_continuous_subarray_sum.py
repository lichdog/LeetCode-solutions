"""
Summary: Whether some subarray of length at least two sums to a multiple of k.
Approach: Prefix sums modulo k; a repeated remainder at distance at least two
gives such a subarray. Seed remainder 0 at index -1.
Time: O(n). Space: O(min(n, k)).
"""
from typing import List


class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        seen = {0: -1}
        prefix = 0
        for i, x in enumerate(nums):
            prefix = (prefix + x) % k
            if prefix in seen:
                if i - seen[prefix] >= 2:
                    return True
            else:
                seen[prefix] = i
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.checkSubarraySum([23, 2, 4, 6, 7], 6) is True
    assert s.checkSubarraySum([23, 2, 6, 4, 7], 6) is True
    assert s.checkSubarraySum([23, 2, 6, 4, 7], 13) is False
    print("OK")
