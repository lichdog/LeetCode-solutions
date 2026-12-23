"""
All distinct non-decreasing subsequences of length at least two.
Approach: backtrack choosing next elements that are not smaller than the last
chosen, skipping duplicate values at each level to avoid repeats.
Time: O(2^n * n) worst case. Space: O(n) besides the output.
"""
from typing import List


class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        out = []

        def backtrack(start, path):
            if len(path) >= 2:
                out.append(list(path))
            used = set()
            for i in range(start, len(nums)):
                if nums[i] in used or (path and nums[i] < path[-1]):
                    continue
                used.add(nums[i])
                path.append(nums[i])
                backtrack(i + 1, path)
                path.pop()

        backtrack(0, [])
        return out


if __name__ == "__main__":
    sol = Solution()
    result = {tuple(x) for x in sol.findSubsequences([4, 6, 7, 7])}
    assert result == {(4, 6), (4, 6, 7), (4, 6, 7, 7), (4, 7), (4, 7, 7),
                      (6, 7), (6, 7, 7), (7, 7)}
    assert sol.findSubsequences([4, 4, 3, 2, 1]) == [[4, 4]]
    print("OK")
