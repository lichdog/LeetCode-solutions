"""
Whether every pair of 1s has at least k zeros between them.
Approach: remember the index of the last 1 seen.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def kLengthApart(self, nums: List[int], k: int) -> bool:
        last = -k - 1
        for i, x in enumerate(nums):
            if x:
                if i - last - 1 < k:
                    return False
                last = i
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.kLengthApart([1, 0, 0, 0, 1, 0, 0, 1], 2) is True
    assert s.kLengthApart([1, 0, 0, 1, 0, 1], 2) is False
    assert s.kLengthApart([1, 1, 1, 1, 1], 0) is True
    print("OK")
