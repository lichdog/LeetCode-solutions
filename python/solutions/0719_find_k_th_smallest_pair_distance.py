"""
k-th smallest absolute difference among all pairs.
Approach: sort; binary search distance, count pairs with two pointers.
Time: O(n log n + n log W). Space: O(1) extra.
"""
from typing import List
class Solution:
    def smallestDistancePair(self, nums: List[int], k: int) -> int:
        a=sorted(nums)
        def count(d):
            j=total=0
            for i in range(len(a)):
                while a[i]-a[j]>d: j+=1
                total+=i-j
            return total
        lo,hi=0,a[-1]-a[0]
        while lo<hi:
            mid=(lo+hi)//2
            if count(mid)<k: lo=mid+1
            else: hi=mid
        return lo
if __name__=="__main__":
    s=Solution()
    assert s.smallestDistancePair([1,3,1],1)==0
    assert s.smallestDistancePair([1,1,1],2)==0
    assert s.smallestDistancePair([1,6,1],3)==5
    print("OK")
