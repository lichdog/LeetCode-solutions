"""
Summary: Maximum |a-b| picking a and b from two different sorted arrays.
Approach: Track the smallest first element and largest last element seen so
far; each new array can pair its ends against those extremes.
Time: O(len(arrays)). Space: O(1).
"""
from typing import List


class Solution:
    def maxDistance(self, arrays: List[List[int]]) -> int:
        lo, hi = arrays[0][0], arrays[0][-1]
        ans = 0
        for arr in arrays[1:]:
            ans = max(ans, abs(arr[-1] - lo), abs(hi - arr[0]))
            lo = min(lo, arr[0])
            hi = max(hi, arr[-1])
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.maxDistance([[1, 2, 3], [4, 5], [1, 2, 3]]) == 4
    assert s.maxDistance([[1], [1]]) == 0
    print("OK")
