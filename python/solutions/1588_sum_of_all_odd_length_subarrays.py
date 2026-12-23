"""
Sum over all subarrays of odd length.
Approach: each element contributes arr[i] times the number of odd-length
subarrays containing it.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def sumOddLengthSubarrays(self, arr: List[int]) -> int:
        n = len(arr)
        total = 0
        for i, x in enumerate(arr):
            starts, ends = i + 1, n - i
            odd_count = ((starts + 1) // 2) * ((ends + 1) // 2) + (starts // 2) * (ends // 2)
            total += x * odd_count
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.sumOddLengthSubarrays([1, 4, 2, 5, 3]) == 58
    assert s.sumOddLengthSubarrays([1, 2]) == 3
    assert s.sumOddLengthSubarrays([10, 11, 12]) == 66
    print("OK")
