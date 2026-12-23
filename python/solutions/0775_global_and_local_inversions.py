"""
Whether global inversion count equals local (adjacent) count.
Approach: true iff no element is displaced more than one from its index.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def isIdealPermutation(self, nums: List[int]) -> bool:
        return all(abs(x-i)<=1 for i,x in enumerate(nums))
if __name__=="__main__":
    s=Solution()
    assert s.isIdealPermutation([1,0,2]) is True
    assert s.isIdealPermutation([1,2,0]) is False
    print("OK")
