"""
Take exactly k cards from either end to maximise the total.
Approach: equivalently minimise the sum of the untouched middle window of
length n-k (sliding window).
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def maxScore(self, cardPoints: List[int], k: int) -> int:
        n = len(cardPoints)
        keep = n - k
        window = sum(cardPoints[:keep])
        smallest = window
        for i in range(keep, n):
            window += cardPoints[i] - cardPoints[i - keep]
            smallest = min(smallest, window)
        return sum(cardPoints) - smallest


if __name__ == "__main__":
    s = Solution()
    assert s.maxScore([1, 2, 3, 4, 5, 6, 1], 3) == 12
    assert s.maxScore([2, 2, 2], 2) == 4
    assert s.maxScore([9, 7, 7, 9, 7, 7, 9], 7) == 55
    assert s.maxScore([1, 1000, 1], 1) == 1
    assert s.maxScore([1, 79, 80, 1, 1, 1, 200, 1], 3) == 202
    print("OK")
