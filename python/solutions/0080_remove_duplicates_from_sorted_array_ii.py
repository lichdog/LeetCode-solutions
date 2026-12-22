"""
Compact a sorted array allowing each value at most twice, in place.
Approach: accept a value unless the two slots behind the write pointer
already hold that same value.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        w = 0
        for x in nums:
            if w < 2 or nums[w-2] != x:
                nums[w] = x; w += 1
        return w
if __name__ == "__main__":
    s=Solution()
    a=[1,1,1,2,2,3]; assert s.removeDuplicates(a)==5 and a[:5]==[1,1,2,2,3]
    a=[0,0,1,1,1,1,2,3,3]; assert s.removeDuplicates(a)==7 and a[:7]==[0,0,1,1,2,3,3]
    print("OK")
