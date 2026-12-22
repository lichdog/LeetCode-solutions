"""
Find the value occurring more than half the time.
Approach: Boyer-Moore voting; pair off differing values, the survivor wins.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        cand, count = None, 0
        for x in nums:
            if count == 0: cand = x
            count += 1 if x == cand else -1
        return cand
if __name__ == "__main__":
    s=Solution()
    assert s.majorityElement([3,2,3])==3
    assert s.majorityElement([2,2,1,1,1,2,2])==2
    print("OK")
