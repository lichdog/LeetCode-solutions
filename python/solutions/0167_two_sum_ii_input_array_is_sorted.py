"""
Two numbers in a sorted array summing to target; return 1-based indices.
Approach: pointers at both ends; move the side that pushes the sum
toward the target.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        lo,hi=0,len(numbers)-1
        while lo<hi:
            total=numbers[lo]+numbers[hi]
            if total==target: return [lo+1,hi+1]
            if total<target: lo+=1
            else: hi-=1
        return []
if __name__ == "__main__":
    s=Solution()
    assert s.twoSum([2,7,11,15],9)==[1,2]
    assert s.twoSum([2,3,4],6)==[1,3]
    assert s.twoSum([-1,0],-1)==[1,2]
    print("OK")
