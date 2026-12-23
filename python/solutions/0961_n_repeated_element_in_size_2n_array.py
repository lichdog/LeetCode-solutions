"""
The value occurring n times in a 2n array whose other values are distinct.
Approach: the first value seen twice must be the repeated one.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def repeatedNTimes(self, nums: List[int]) -> int:
        seen = set()
        for x in nums:
            if x in seen:
                return x
            seen.add(x)
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.repeatedNTimes([1, 2, 3, 3]) == 3
    assert sol.repeatedNTimes([2, 1, 2, 5, 3, 2]) == 2
    assert sol.repeatedNTimes([5, 1, 5, 2, 5, 3, 5, 4]) == 5
    print("OK")
