"""
Order a subset of dishes to maximise sum of satisfaction * position
(positions from 1); cooking nothing scores 0.
Approach: sort ascending, then greedily prepend dishes while the running
suffix sum stays positive.
Time: O(n log n). Space: O(1).
"""
from typing import List


class Solution:
    def maxSatisfaction(self, satisfaction: List[int]) -> int:
        satisfaction.sort(reverse=True)
        total = suffix = 0
        for x in satisfaction:
            suffix += x
            if suffix <= 0:
                break
            total += suffix
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.maxSatisfaction([-1, -8, 0, 5, -9]) == 14
    assert s.maxSatisfaction([4, 3, 2]) == 20
    assert s.maxSatisfaction([-1, -4, -5]) == 0
    print("OK")
