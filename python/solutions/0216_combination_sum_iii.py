"""
All sets of k distinct digits 1-9 that add up to n.
Approach: backtrack over increasing digits, pruning when the
remaining sum cannot be reached with the digits left to pick.
Time: O(C(9, k)). Space: O(k).
"""
from typing import List


class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        result = []
        path = []

        def backtrack(start, remaining):
            if len(path) == k:
                if remaining == 0:
                    result.append(list(path))
                return
            for d in range(start, 10):
                if d > remaining:
                    break
                path.append(d)
                backtrack(d + 1, remaining - d)
                path.pop()

        backtrack(1, n)
        return result


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.combinationSum3(3, 7)) == [[1, 2, 4]]
    assert sorted(sol.combinationSum3(3, 9)) == [[1, 2, 6], [1, 3, 5], [2, 3, 4]]
    assert sol.combinationSum3(4, 1) == []
    print("OK")
