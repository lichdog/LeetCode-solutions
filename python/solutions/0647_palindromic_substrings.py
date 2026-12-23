"""
Summary: Count substrings that are palindromes.
Approach: Expand around each centre (single character and between characters)
counting every palindromic radius.
Time: O(n^2). Space: O(1).
"""


class Solution:
    def countSubstrings(self, s: str) -> int:
        ans = 0
        for centre in range(2 * len(s) - 1):
            left, right = centre // 2, centre // 2 + centre % 2
            while left >= 0 and right < len(s) and s[left] == s[right]:
                ans += 1
                left -= 1
                right += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.countSubstrings("abc") == 3
    assert s.countSubstrings("aaa") == 6
    print("OK")
