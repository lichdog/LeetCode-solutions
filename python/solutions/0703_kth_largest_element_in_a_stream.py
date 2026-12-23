"""
Maintain k-th largest of a stream.
Approach: min-heap capped at size k; top is answer.
Time: O(log k) per add. Space: O(k).
"""
import heapq
from typing import List
class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        self.k=k; self.heap=list(nums); heapq.heapify(self.heap)
        while len(self.heap)>k: heapq.heappop(self.heap)
    def add(self, val: int) -> int:
        heapq.heappush(self.heap,val)
        if len(self.heap)>self.k: heapq.heappop(self.heap)
        return self.heap[0]
if __name__=="__main__":
    o=KthLargest(3,[4,5,8,2])
    assert [o.add(x) for x in (3,5,10,9,4)]==[4,5,5,8,8]
    print("OK")
