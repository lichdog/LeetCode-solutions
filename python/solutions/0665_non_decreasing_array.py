"""
Whether changing at most one element makes the array non-decreasing.
Approach: at a descent, lower previous or raise current depending on context.
Time: O(n). Space: O(1).
"""
from typing import List

class Solution:
    def checkPossibility(self, nums: List[int]) -> bool:
        a=list(nums); changed=False
        for i in range(1,len(a)):
            if a[i]<a[i-1]:
                if changed: return False
                changed=True
                if i>=2 and a[i]<a[i-2]: a[i]=a[i-1]
                else: a[i-1]=a[i]
        return True

if __name__=="__main__":
    s=Solution()
    assert s.checkPossibility([4,2,3]) is True
    assert s.checkPossibility([4,2,1]) is False
    print("OK")
