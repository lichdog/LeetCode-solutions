"""
Longest palindrome that can be built from a string's letters.
Approach: use every pair of equal letters, plus one spare letter as centre
if any count is odd.
Time: O(n). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def longestPalindrome(self, s: str) -> int:
        counts = Counter(s)
        pairs = sum(c // 2 * 2 for c in counts.values())
        return pairs + (1 if any(c % 2 for c in counts.values()) else 0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestPalindrome("abccccdd") == 7
    assert sol.longestPalindrome("a") == 1
    assert sol.longestPalindrome("aa") == 2
    print("OK")
