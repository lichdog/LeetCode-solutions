"""
Rearrange barcodes so no two adjacent are equal (always possible).
Approach: max-heap by remaining count, always placing the most frequent allowed code.
Time: O(n log n). Space: O(n).
"""
import heapq
from collections import Counter
from typing import List


class Solution:
    def rearrangeBarcodes(self, barcodes: List[int]) -> List[int]:
        heap = [(-count, code) for code, count in Counter(barcodes).items()]
        heapq.heapify(heap)
        out = []
        prev = None
        while heap:
            neg, code = heapq.heappop(heap)
            out.append(code)
            if prev:
                heapq.heappush(heap, prev)
            prev = (neg + 1, code) if neg + 1 else None
        return out


if __name__ == "__main__":
    sol = Solution()
    for barcodes in ([1, 1, 1, 2, 2, 2], [1, 1, 1, 1, 2, 2, 3, 3]):
        result = sol.rearrangeBarcodes(barcodes)
        assert sorted(result) == sorted(barcodes)
        assert all(a != b for a, b in zip(result, result[1:]))
    print("OK")
