"""
Subarrays whose maximum lies in [left, right].
Approach: count subarrays with max <= right minus max < left.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def numSubarrayBoundedMax(self, nums: List[int], left: int, right: int) -> int:
        def count(bound):
            total=run=0
            for x in nums:
                run=run+1 if x<=bound else 0
                total+=run
            return total
        return count(right)-count(left-1)
if __name__=="__main__":
    s=Solution()
    assert s.numSubarrayBoundedMax([2,1,4,3],2,3)==3
    assert s.numSubarrayBoundedMax([2,9,2,5,6],2,8)==7
    print("OK")
