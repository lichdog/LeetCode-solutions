"""
Largest h such that at least h papers have at least h citations each.
Approach: sort descending; h grows while the h-th paper clears the bar.
Time O(n log n), Space O(1) extra (in-place sort).
"""
from typing import List
class Solution:
    def hIndex(self, citations: List[int]) -> int:
        citations.sort(reverse=True)
        h=0
        for i,c in enumerate(citations,1):
            if c>=i: h=i
            else: break
        return h
if __name__ == "__main__":
    s=Solution()
    assert s.hIndex([3,0,6,1,5])==3
    assert s.hIndex([1,3,1])==1
    print("OK")
