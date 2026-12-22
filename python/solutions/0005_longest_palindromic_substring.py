"""
Summary: Return the longest palindromic substring of a string.
Approach: Expand outward from every possible centre (each character and
each gap between characters), remembering the widest palindrome found.
Complexity: O(n^2) time, O(1) extra space.
"""

class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = ""
        for centre in range(len(s)):
            for lo, hi in ((centre, centre), (centre, centre + 1)):
                while lo >= 0 and hi < len(s) and s[lo] == s[hi]:
                    lo -= 1
                    hi += 1
                if hi - lo - 1 > len(best):
                    best = s[lo + 1:hi]
        return best

if __name__ == "__main__":
    sol = Solution()
    assert sol.longestPalindrome("babad") in ("bab", "aba")
    assert sol.longestPalindrome("cbbd") == "bb"
    print("OK")
