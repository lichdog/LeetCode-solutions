"""
Largest subset where every pair has one dividing the other.
Approach: sort, then DP for the longest chain ending at each element (only
neighbours in the chain need checking once sorted), and rebuild it.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def largestDivisibleSubset(self, nums: List[int]) -> List[int]:
        nums.sort()
        n = len(nums)
        length = [1] * n
        prev = [-1] * n
        best = 0
        for i in range(n):
            for j in range(i):
                if nums[i] % nums[j] == 0 and length[j] + 1 > length[i]:
                    length[i] = length[j] + 1
                    prev[i] = j
            if length[i] > length[best]:
                best = i
        out = []
        while best != -1:
            out.append(nums[best])
            best = prev[best]
        return out[::-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.largestDivisibleSubset([1, 2, 3]) in ([1, 2], [1, 3])
    assert sol.largestDivisibleSubset([1, 2, 4, 8]) == [1, 2, 4, 8]
    print("OK")
