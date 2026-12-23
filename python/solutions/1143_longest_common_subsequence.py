"""
Length of the longest sequence that is a subsequence of both strings.
Approach: classic DP over prefixes with two rolling rows; matching
characters extend the diagonal, otherwise take the better neighbour.
Time: O(m*n). Space: O(n).
"""


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        if len(text2) > len(text1):
            text1, text2 = text2, text1
        prev = [0] * (len(text2) + 1)
        for a in text1:
            cur = [0]
            for j, b in enumerate(text2, 1):
                cur.append(prev[j - 1] + 1 if a == b
                           else max(prev[j], cur[-1]))
            prev = cur
        return prev[-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestCommonSubsequence("abcde", "ace") == 3
    assert sol.longestCommonSubsequence("abc", "abc") == 3
    assert sol.longestCommonSubsequence("abc", "def") == 0
    print("OK")
