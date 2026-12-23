"""
Maximum of values[i] + values[j] + i - j over i < j.
Approach: scan keeping the best values[i] + i seen so far.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxScoreSightseeingPair(self, values: List[int]) -> int:
        best_left = values[0]
        best = 0
        for j in range(1, len(values)):
            best = max(best, best_left + values[j] - j)
            best_left = max(best_left, values[j] + j)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxScoreSightseeingPair([8, 1, 5, 2, 6]) == 11
    assert sol.maxScoreSightseeingPair([1, 2]) == 2
    print("OK")
