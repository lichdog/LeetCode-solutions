"""
Most children contented when each gets at most one cookie at least as large
as their greed factor.
Approach: sort both lists and give the smallest sufficient cookie to the
least greedy remaining child.
Time: O(n log n + m log m). Space: O(1).
"""
from typing import List


class Solution:
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()
        s.sort()
        child = cookie = 0
        while child < len(g) and cookie < len(s):
            if s[cookie] >= g[child]:
                child += 1
            cookie += 1
        return child


if __name__ == "__main__":
    sol = Solution()
    assert sol.findContentChildren([1, 2, 3], [1, 1]) == 1
    assert sol.findContentChildren([1, 2], [1, 2, 3]) == 2
    print("OK")
