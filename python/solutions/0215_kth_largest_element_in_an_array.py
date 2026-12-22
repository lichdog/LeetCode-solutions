"""
Summary: Return the element that would sit at position k in descending order.
Approach: Keep a min-heap containing only the k largest values seen so far;
its root is therefore the kth largest once all values are processed.
Complexity: O(n log k) time, O(k) space.
"""
import heapq
from typing import List

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for x in nums:
            heapq.heappush(heap, x)
            if len(heap) > k:
                heapq.heappop(heap)
        return heap[0]

if __name__ == "__main__":
    s = Solution()
    assert s.findKthLargest([3, 2, 1, 5, 6, 4], 2) == 5
    assert s.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    print("OK")
