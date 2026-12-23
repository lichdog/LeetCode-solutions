"""
Count length-k subarrays whose average is at least threshold.
Approach: sliding window sum, compared against k * threshold.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def numOfSubarrays(self, arr: List[int], k: int, threshold: int) -> int:
        window = sum(arr[:k])
        count = window >= k * threshold
        for i in range(k, len(arr)):
            window += arr[i] - arr[i - k]
            count += window >= k * threshold
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.numOfSubarrays([2, 2, 2, 2, 5, 5, 5, 8], 3, 4) == 3
    assert s.numOfSubarrays([11, 13, 17, 23, 29, 31, 7, 5, 2, 3], 3, 5) == 6
    print("OK")
