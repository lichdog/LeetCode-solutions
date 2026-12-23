"""
Summary: Shortest range containing at least one number from each of k sorted
lists.
Approach: Merge with a min-heap holding one element per list while tracking
the current maximum; advance the list supplying the minimum.
Time: O(N log k). Space: O(k).
"""
import heapq
from typing import List


class Solution:
    def smallestRange(self, nums: List[List[int]]) -> List[int]:
        heap = [(lst[0], i, 0) for i, lst in enumerate(nums)]
        heapq.heapify(heap)
        current_max = max(lst[0] for lst in nums)
        best = [heap[0][0], current_max]
        while True:
            value, i, j = heapq.heappop(heap)
            if current_max - value < best[1] - best[0]:
                best = [value, current_max]
            if j + 1 == len(nums[i]):
                return best
            nxt = nums[i][j + 1]
            current_max = max(current_max, nxt)
            heapq.heappush(heap, (nxt, i, j + 1))


if __name__ == "__main__":
    s = Solution()
    assert s.smallestRange([[4, 10, 15, 24, 26], [0, 9, 12, 20],
                            [5, 18, 22, 30]]) == [20, 24]
    assert s.smallestRange([[1, 2, 3], [1, 2, 3], [1, 2, 3]]) == [1, 1]
    print("OK")
