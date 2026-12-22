"""
Each entry caps how far you can jump; can you reach the last index?
Approach: greedily track the farthest reachable index; fail if stuck behind it.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        reach=0
        for i,x in enumerate(nums):
            if i>reach: return False
            reach=max(reach,i+x)
        return True
if __name__ == "__main__":
    s=Solution()
    assert s.canJump([2,3,1,1,4]) is True
    assert s.canJump([3,2,1,0,4]) is False
    print("OK")
