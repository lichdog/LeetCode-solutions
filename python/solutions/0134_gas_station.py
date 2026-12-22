"""
Find a starting station for a circular trip, or report impossible.
Approach: if total fuel covers total cost a start exists; restart the
candidate after any point where the running tank goes negative.
Time O(n), Space O(1).
"""
from typing import List
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        if sum(gas)<sum(cost): return -1
        start=tank=0
        for i,(g,c) in enumerate(zip(gas,cost)):
            tank+=g-c
            if tank<0:
                start=i+1; tank=0
        return start
if __name__ == "__main__":
    s=Solution()
    assert s.canCompleteCircuit([1,2,3,4,5],[3,4,5,1,2])==3
    assert s.canCompleteCircuit([2,3,4],[3,4,3])==-1
    print("OK")
