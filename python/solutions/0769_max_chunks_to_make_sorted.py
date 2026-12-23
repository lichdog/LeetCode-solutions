"""
Max chunks of a permutation of 0..n-1 each sortable independently.
Approach: cut when running maximum equals index.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def maxChunksToSorted(self, arr: List[int]) -> int:
        best=chunks=0
        for i,x in enumerate(arr):
            best=max(best,x)
            if best==i: chunks+=1
        return chunks
if __name__=="__main__":
    s=Solution()
    assert s.maxChunksToSorted([4,3,2,1,0])==1
    assert s.maxChunksToSorted([1,0,2,3,4])==4
    print("OK")
