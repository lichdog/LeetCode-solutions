"""
List every distinct subset of a multiset.
Approach: sort, then backtrack while skipping a duplicate value at the same recursion level.
Time: O(n * 2^n). Space: O(n) besides output.
"""
from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res, path = [], []

        def backtrack(start):
            res.append(path[:])
            for i in range(start, len(nums)):
                if i > start and nums[i] == nums[i - 1]:
                    continue
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        backtrack(0)
        return res


if __name__ == "__main__":
    sol = Solution()
    norm = lambda xs: sorted(sorted(x) for x in xs)
    assert norm(sol.subsetsWithDup([1, 2, 2])) == norm([[], [1], [1, 2], [1, 2, 2], [2], [2, 2]])
    assert norm(sol.subsetsWithDup([0])) == norm([[], [0]])
    print("OK")
