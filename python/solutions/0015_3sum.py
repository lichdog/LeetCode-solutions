"""
All unique triples summing to zero.
Approach: sort; fix one value (skipping repeats), then two-pointer sweep
for the complementary pair, skipping duplicate values after a hit.
Time O(n^2), Space O(1) extra besides output.
"""
from typing import List
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort(); out=[]
        for i,x in enumerate(nums):
            if x>0: break
            if i and x==nums[i-1]: continue
            lo,hi=i+1,len(nums)-1
            while lo<hi:
                total=x+nums[lo]+nums[hi]
                if total<0: lo+=1
                elif total>0: hi-=1
                else:
                    out.append([x,nums[lo],nums[hi]])
                    lo+=1; hi-=1
                    while lo<hi and nums[lo]==nums[lo-1]: lo+=1
                    while lo<hi and nums[hi]==nums[hi+1]: hi-=1
        return out
if __name__ == "__main__":
    s=Solution()
    assert s.threeSum([-1,0,1,2,-1,-4])==[[-1,-1,2],[-1,0,1]]
    assert s.threeSum([0,1,1])==[]
    assert s.threeSum([0,0,0])==[[0,0,0]]
    print("OK")
