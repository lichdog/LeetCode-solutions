"""
List all distinct permutations of a multiset.
Approach: backtrack over a frequency counter so equal values are never branched on twice.
Time: O(n * n!). Space: O(n) besides output.
"""
from collections import Counter
from typing import List


class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        counts = Counter(nums)
        res, path = [], []

        def backtrack():
            if len(path) == len(nums):
                res.append(path[:])
                return
            for x in counts:
                if counts[x]:
                    counts[x] -= 1
                    path.append(x)
                    backtrack()
                    path.pop()
                    counts[x] += 1

        backtrack()
        return res


if __name__ == "__main__":
    sol = Solution()
    norm = lambda xs: sorted(xs)
    assert norm(sol.permuteUnique([1, 1, 2])) == norm([[1, 1, 2], [1, 2, 1], [2, 1, 1]])
    assert norm(sol.permuteUnique([1, 2, 3])) == norm([[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]])
    print("OK")
