"""
Summary: Pair up 2n numbers to maximise the sum of the smaller element of each
pair.
Approach: Sort and sum elements at even indices, pairing neighbours.
Time: O(n log n). Space: O(n) for the sort.
"""
from typing import List


class Solution:
    def arrayPairSum(self, nums: List[int]) -> int:
        return sum(sorted(nums)[::2])


if __name__ == "__main__":
    s = Solution()
    assert s.arrayPairSum([1, 4, 3, 2]) == 4
    assert s.arrayPairSum([6, 2, 6, 5, 1, 2]) == 9
    print("OK")
