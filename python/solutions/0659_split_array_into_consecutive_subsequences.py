"""
Whether array splits into consecutive subsequences each of length >= 3.
Approach: greedy counts; extend a subsequence ending at x-1 if possible,
otherwise start a new triple x,x+1,x+2.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List

class Solution:
    def isPossible(self, nums: List[int]) -> bool:
        left=Counter(nums); ends=Counter()
        for x in nums:
            if left[x]==0: continue
            left[x]-=1
            if ends[x-1]>0:
                ends[x-1]-=1; ends[x]+=1
            elif left[x+1]>0 and left[x+2]>0:
                left[x+1]-=1; left[x+2]-=1; ends[x+2]+=1
            else: return False
        return True

if __name__=="__main__":
    s=Solution()
    assert s.isPossible([1,2,3,3,4,5]) is True
    assert s.isPossible([1,2,3,3,4,4,5,5]) is True
    assert s.isPossible([1,2,3,4,4,5]) is False
    print("OK")
