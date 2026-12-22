"""
Whether some three indices in order hold strictly increasing values.
Approach: keep the smallest value seen and the smallest possible middle value; anything larger than both completes a triplet.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def increasingTriplet(self, nums: List[int]) -> bool:
        first = second = float("inf")
        for x in nums:
            if x <= first:
                first = x
            elif x <= second:
                second = x
            else:
                return True
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.increasingTriplet([1, 2, 3, 4, 5]) is True
    assert sol.increasingTriplet([5, 4, 3, 2, 1]) is False
    assert sol.increasingTriplet([2, 1, 5, 0, 4, 6]) is True
    print("OK")
