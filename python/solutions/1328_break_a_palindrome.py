"""
Change exactly one character so the string is no longer a palindrome and is
lexicographically smallest; empty string if impossible (length 1).
Approach: turn the first non-'a' in the first half into 'a'; if none, change
the last character to 'b'.
Time: O(n). Space: O(n).
"""


class Solution:
    def breakPalindrome(self, palindrome: str) -> str:
        n = len(palindrome)
        if n == 1:
            return ""
        chars = list(palindrome)
        for i in range(n // 2):
            if chars[i] != "a":
                chars[i] = "a"
                return "".join(chars)
        chars[-1] = "b"
        return "".join(chars)


if __name__ == "__main__":
    s = Solution()
    assert s.breakPalindrome("abccba") == "aaccba"
    assert s.breakPalindrome("a") == ""
    assert s.breakPalindrome("aa") == "ab"
    print("OK")
