"""
Summary: Longest set formed by repeatedly following indices nums[i] from a
starting index, where nums is a permutation of 0..n-1.
Approach: Each component is a cycle; walk unvisited indices marking them and
record cycle lengths.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def arrayNesting(self, nums: List[int]) -> int:
        seen = [False] * len(nums)
        ans = 0
        for start in range(len(nums)):
            if seen[start]:
                continue
            length, i = 0, start
            while not seen[i]:
                seen[i] = True
                i = nums[i]
                length += 1
            ans = max(ans, length)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.arrayNesting([5, 4, 0, 3, 1, 6, 2]) == 4
    assert s.arrayNesting([0, 1, 2]) == 1
    print("OK")
