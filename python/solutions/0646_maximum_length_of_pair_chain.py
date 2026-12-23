"""
Summary: Longest chain of pairs where each pair second value is below the
next pair first value.
Approach: Greedy by earliest finishing second value, taking every pair that
starts after the last taken finish.
Time: O(n log n). Space: O(n) for the sort.
"""
from typing import List


class Solution:
    def findLongestChain(self, pairs: List[List[int]]) -> int:
        ans = 0
        last_end = float("-inf")
        for start, end in sorted(pairs, key=lambda p: p[1]):
            if start > last_end:
                ans += 1
                last_end = end
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.findLongestChain([[1, 2], [2, 3], [3, 4]]) == 2
    assert s.findLongestChain([[1, 2], [7, 8], [4, 5]]) == 3
    print("OK")
