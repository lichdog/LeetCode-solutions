"""
Fewest cuts needed so every piece of the string is a palindrome.
Approach: DP where cuts[i] is the answer for the prefix s[:i]; expand
palindromes around every centre and relax cuts at their right end.
Time: O(n^2). Space: O(n).
"""


class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        cuts = [i - 1 for i in range(n + 1)]  # worst case: cut everywhere
        for centre in range(n):
            for lo, hi in ((centre, centre), (centre, centre + 1)):
                while lo >= 0 and hi < n and s[lo] == s[hi]:
                    cuts[hi + 1] = min(cuts[hi + 1], cuts[lo] + 1)
                    lo -= 1
                    hi += 1
        return cuts[n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.minCut("aab") == 1
    assert sol.minCut("a") == 0
    assert sol.minCut("ab") == 1
    print("OK")
