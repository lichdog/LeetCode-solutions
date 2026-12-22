"""
List every subset of a set of distinct integers.
Approach: backtrack, recording the current path at each node before extending it.
Time: O(n * 2^n). Space: O(n) besides output.
"""
from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res, path = [], []

        def backtrack(start):
            res.append(path[:])
            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return res


if __name__ == "__main__":
    sol = Solution()
    norm = lambda xs: sorted(sorted(x) for x in xs)
    assert norm(sol.subsets([1, 2, 3])) == norm([[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]])
    assert norm(sol.subsets([0])) == norm([[], [0]])
    print("OK")
