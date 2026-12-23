"""
Length of the longest contiguous mountain (strictly up then strictly
down, at least 3 long), or 0.
Approach: expand around each peak, walking down both slopes.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def longestMountain(self, arr: List[int]) -> int:
        ans = 0
        for i in range(1, len(arr)-1):
            if arr[i-1] < arr[i] > arr[i+1]:
                l = i
                while l > 0 and arr[l-1] < arr[l]:
                    l -= 1
                r = i
                while r < len(arr)-1 and arr[r] > arr[r+1]:
                    r += 1
                ans = max(ans, r - l + 1)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.longestMountain([2,1,4,7,3,2,5]) == 5
    assert s.longestMountain([2,2,2]) == 0
    print("OK")
