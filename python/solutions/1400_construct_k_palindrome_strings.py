"""
Whether the letters of s can form exactly k non-empty palindromes.
Approach: need k <= len(s) and at most k letters with odd counts (each odd
letter must sit at some palindrome's centre).
Time: O(n). Space: O(1) alphabet.
"""
from collections import Counter


class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        if k > len(s):
            return False
        odd = sum(c % 2 for c in Counter(s).values())
        return odd <= k


if __name__ == "__main__":
    s = Solution()
    assert s.canConstruct("annabelle", 2) is True
    assert s.canConstruct("leetcode", 3) is False
    assert s.canConstruct("true", 4) is True
    assert s.canConstruct("yzyzyzyzyzyzyzy", 2) is True
    assert s.canConstruct("cr", 7) is False
    print("OK")
