"""
Merge all overlapping intervals into a disjoint covering set.
Approach: sort by start; extend the current interval while the next
one overlaps or touches it, otherwise emit it.
Time: O(n log n). Space: O(n) for the output.
"""
from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        ans = []
        for start, end in sorted(intervals):
            if ans and start <= ans[-1][1]:
                ans[-1][1] = max(ans[-1][1], end)
            else:
                ans.append([start, end])
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == \
        [[1, 6], [8, 10], [15, 18]]
    assert sol.merge([[1, 4], [4, 5]]) == [[1, 5]]
    print("OK")
