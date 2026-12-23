"""
Longest subsequence forming an arithmetic progression with the given
common difference.
Approach: hash map from value to the best progression length ending with
that value; each x extends the progression ending at x - difference.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def longestSubsequence(self, arr: List[int], difference: int) -> int:
        best_ending = {}
        ans = 0
        for x in arr:
            length = best_ending.get(x - difference, 0) + 1
            best_ending[x] = max(best_ending.get(x, 0), length)
            ans = max(ans, length)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestSubsequence([1, 2, 3, 4], 1) == 4
    assert sol.longestSubsequence([1, 3, 5, 7], 1) == 1
    assert sol.longestSubsequence([1, 5, 7, 8, 5, 3, 4, 2, 1], -2) == 4
    print("OK")
