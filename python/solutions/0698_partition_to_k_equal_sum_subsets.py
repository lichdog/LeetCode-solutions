"""
Whether array partitions into k subsets of equal sum.
Approach: backtracking largest-first into k bins with pruning.
Time: O(k^n) worst. Space: O(n+k).
"""
from typing import List
class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        total=sum(nums)
        if total%k: return False
        target=total//k; nums=sorted(nums,reverse=True)
        if nums[0]>target: return False
        bins=[0]*k
        def dfs(i):
            if i==len(nums): return True
            seen=set()
            for b in range(k):
                if bins[b]+nums[i]<=target and bins[b] not in seen:
                    seen.add(bins[b]); bins[b]+=nums[i]
                    if dfs(i+1): return True
                    bins[b]-=nums[i]
                    if bins[b]==0: break
            return False
        return dfs(0)
if __name__=="__main__":
    s=Solution()
    assert s.canPartitionKSubsets([4,3,2,3,5,2,1],4) is True
    assert s.canPartitionKSubsets([1,2,3,4],3) is False
    print("OK")
