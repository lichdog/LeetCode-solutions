"""
Intersections of two sorted lists of disjoint closed intervals.
Approach: two pointers, emit overlap of current pair, advance the one ending first.
Time: O(n + m). Space: O(n + m) for output.
"""
from typing import List


class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        i = j = 0
        out = []
        while i < len(firstList) and j < len(secondList):
            lo = max(firstList[i][0], secondList[j][0])
            hi = min(firstList[i][1], secondList[j][1])
            if lo <= hi:
                out.append([lo, hi])
            if firstList[i][1] < secondList[j][1]:
                i += 1
            else:
                j += 1
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.intervalIntersection(
        [[0, 2], [5, 10], [13, 23], [24, 25]],
        [[1, 5], [8, 12], [15, 24], [25, 26]],
    ) == [[1, 2], [5, 5], [8, 10], [15, 23], [24, 24], [25, 25]]
    assert sol.intervalIntersection([[1, 3], [5, 9]], []) == []
    print("OK")
