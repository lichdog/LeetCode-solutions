"""
Delete every occurrence of a value in place and report the new length.
Approach: a write pointer copies only values that should stay.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        w = 0
        for x in nums:
            if x != val:
                nums[w] = x; w += 1
        return w
if __name__ == "__main__":
    s = Solution()
    a=[3,2,2,3]; k=s.removeElement(a,3); assert k==2 and sorted(a[:k])==[2,2]
    a=[0,1,2,2,3,0,4,2]; k=s.removeElement(a,2); assert k==5 and sorted(a[:k])==[0,0,1,3,4]
    print("OK")
