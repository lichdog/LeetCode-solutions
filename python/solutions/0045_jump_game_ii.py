"""
Minimum jumps to reach the last index (reachability guaranteed).
Approach: BFS in layers; within the current jump range, note the farthest
landing spot, then spend a jump when the range ends.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def jump(self, nums: List[int]) -> int:
        jumps=cur_end=farthest=0
        for i in range(len(nums)-1):
            farthest=max(farthest,i+nums[i])
            if i==cur_end:
                jumps+=1; cur_end=farthest
        return jumps
if __name__ == "__main__":
    s=Solution()
    assert s.jump([2,3,1,1,4])==2
    assert s.jump([2,3,0,1,4])==2
    print("OK")
