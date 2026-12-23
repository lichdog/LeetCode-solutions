"""
Only decreasing elements, make the array zigzag (either every even index
is below its neighbours, or every odd index is); return the minimum
total number of decrements.
Approach: try both parities as the valleys; for each valley lower it to
one below the smaller neighbour if needed, independently.
Time: O(n). Space: O(1).
"""
from typing import List


class Solution:
    def movesToMakeZigzag(self, nums: List[int]) -> int:
        def cost(parity):
            total = 0
            for i in range(parity, len(nums), 2):
                limit = min(nums[i - 1] if i else 10 ** 9,
                            nums[i + 1] if i + 1 < len(nums) else 10 ** 9)
                total += max(0, nums[i] - limit + 1)
            return total

        return min(cost(0), cost(1))


if __name__ == "__main__":
    sol = Solution()
    assert sol.movesToMakeZigzag([1, 2, 3]) == 2
    assert sol.movesToMakeZigzag([9, 6, 1, 6, 2]) == 4
    print("OK")
