"""
Whether a string is made by repeating a shorter substring.
Approach: a repeated string occurs inside its own doubling, shifted by one
period; searching s in (s + s)[1:-1] detects exactly that.
Time: O(n). Space: O(n).
"""


class Solution:
    def repeatedSubstringPattern(self, s: str) -> bool:
        return s in (s + s)[1:-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.repeatedSubstringPattern("abab") is True
    assert sol.repeatedSubstringPattern("aba") is False
    assert sol.repeatedSubstringPattern("abcabcabcabc") is True
    print("OK")
