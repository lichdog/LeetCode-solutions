"""
Longest run of consecutive ones in a binary array.
Approach: one scan tracking the current run, resetting on zeros.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        best = run = 0
        for x in nums:
            run = run + 1 if x == 1 else 0
            best = max(best, run)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.findMaxConsecutiveOnes([1, 1, 0, 1, 1, 1]) == 3
    assert sol.findMaxConsecutiveOnes([1, 0, 1, 1, 0, 1]) == 2
    print("OK")
