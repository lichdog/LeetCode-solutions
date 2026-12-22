"""
Shortest palindrome obtainable by adding characters at the front.
Approach: KMP prefix function on s + '#' + reversed(s); its last
value is the longest palindromic prefix of s, and the remaining
suffix, reversed, is exactly what must be prepended.
Time: O(n). Space: O(n).
"""


class Solution:
    def shortestPalindrome(self, s: str) -> str:
        combined = s + "#" + s[::-1]
        pi = [0] * len(combined)
        for i in range(1, len(combined)):
            j = pi[i - 1]
            while j > 0 and combined[i] != combined[j]:
                j = pi[j - 1]
            if combined[i] == combined[j]:
                j += 1
            pi[i] = j
        keep = pi[-1] if pi else 0
        return s[keep:][::-1] + s


if __name__ == "__main__":
    sol = Solution()
    assert sol.shortestPalindrome("aacecaaa") == "aaacecaaa"
    assert sol.shortestPalindrome("abcd") == "dcbabcd"
    print("OK")
