"""
Compact a sorted array so each distinct value appears once, in place.
Approach: write pointer advances only when a new value is seen.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        if not nums: return 0
        w = 1
        for x in nums[1:]:
            if x != nums[w-1]:
                nums[w] = x; w += 1
        return w
if __name__ == "__main__":
    s=Solution()
    a=[1,1,2]; assert s.removeDuplicates(a)==2 and a[:2]==[1,2]
    a=[0,0,1,1,1,2,2,3,3,4]; assert s.removeDuplicates(a)==5 and a[:5]==[0,1,2,3,4]
    print("OK")
