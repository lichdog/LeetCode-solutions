"""
Start indices of three non-overlapping length-k subarrays with max total,
lexicographically smallest on ties.
Approach: prefix sums, best left window, best right window, scan middle.
Time: O(n). Space: O(n).
"""
from typing import List
class Solution:
    def maxSumOfThreeSubarrays(self, nums: List[int], k: int) -> List[int]:
        n=len(nums); pref=[0]
        for x in nums: pref.append(pref[-1]+x)
        w=[pref[i+k]-pref[i] for i in range(n-k+1)]
        left=[0]*len(w)
        for i in range(1,len(w)): left[i]=i if w[i]>w[left[i-1]] else left[i-1]
        right=[len(w)-1]*len(w)
        for i in range(len(w)-2,-1,-1): right[i]=i if w[i]>=w[right[i+1]] else right[i+1]
        best=-1; ans=None
        for mid in range(k,len(w)-k):
            total=w[left[mid-k]]+w[mid]+w[right[mid+k]]
            if total>best: best=total; ans=[left[mid-k],mid,right[mid+k]]
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.maxSumOfThreeSubarrays([1,2,1,2,6,7,5,1],2)==[0,3,5]
    assert s.maxSumOfThreeSubarrays([1,2,1,2,1,2,1,2,1],2)==[0,2,4]
    print("OK")
