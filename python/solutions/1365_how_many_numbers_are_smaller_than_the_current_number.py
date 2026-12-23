"""
For each element, how many elements in the array are strictly smaller.
Approach: frequency table over the value range, then prefix counts.
Time: O(n + range). Space: O(range).
"""
from typing import List


class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        freq = [0] * 101
        for x in nums:
            freq[x] += 1
        smaller, running = {}, 0
        for v in range(101):
            smaller[v] = running
            running += freq[v]
        return [smaller[x] for x in nums]


if __name__ == "__main__":
    s = Solution()
    assert s.smallerNumbersThanCurrent([8, 1, 2, 2, 3]) == [4, 0, 1, 1, 3]
    assert s.smallerNumbersThanCurrent([6, 5, 4, 8]) == [2, 1, 0, 3]
    assert s.smallerNumbersThanCurrent([7, 7, 7, 7]) == [0, 0, 0, 0]
    print("OK")
