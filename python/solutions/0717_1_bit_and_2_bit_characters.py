"""
Whether last character must be one-bit given 0 and 10/11 encodings.
Approach: scan, skipping the bit after a 1.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def isOneBitCharacter(self, bits: List[int]) -> bool:
        i=0
        while i<len(bits)-1: i+=2 if bits[i] else 1
        return i==len(bits)-1
if __name__=="__main__":
    s=Solution()
    assert s.isOneBitCharacter([1,0,0]) is True
    assert s.isOneBitCharacter([1,1,1,0]) is False
    print("OK")
