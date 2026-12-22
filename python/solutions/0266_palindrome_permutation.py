"""
Whether the letters of a string can be rearranged into a palindrome.
Approach: a palindrome allows at most one character with an odd count.
Time: O(n). Space: O(1) for a fixed alphabet.
"""
from collections import Counter


class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        return sum(count % 2 for count in Counter(s).values()) <= 1


if __name__ == "__main__":
    sol = Solution()
    assert sol.canPermutePalindrome("code") is False
    assert sol.canPermutePalindrome("aab") is True
    assert sol.canPermutePalindrome("carerac") is True
    print("OK")
