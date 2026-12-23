"""
Shortest string having both given strings as subsequences.
Approach: LCS dynamic program, then walk it back merging unmatched characters.
Time: O(n * m). Space: O(n * m).
"""


class Solution:
    def shortestCommonSupersequence(self, str1: str, str2: str) -> str:
        n, m = len(str1), len(str2)
        dp = [[0] * (m + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                dp[i][j] = dp[i + 1][j + 1] + 1 if str1[i] == str2[j] else max(dp[i + 1][j], dp[i][j + 1])
        out = []
        i = j = 0
        while i < n and j < m:
            if str1[i] == str2[j]:
                out.append(str1[i])
                i += 1
                j += 1
            elif dp[i + 1][j] >= dp[i][j + 1]:
                out.append(str1[i])
                i += 1
            else:
                out.append(str2[j])
                j += 1
        return ''.join(out) + str1[i:] + str2[j:]


if __name__ == "__main__":
    sol = Solution()

    def is_subseq(sub, s):
        it = iter(s)
        return all(any(c == ch for c in it) for ch in sub)

    result = sol.shortestCommonSupersequence("abac", "cab")
    assert len(result) == 5 and is_subseq("abac", result) and is_subseq("cab", result)
    result = sol.shortestCommonSupersequence("aaaaaaaa", "aaaaaaaa")
    assert result == "aaaaaaaa"
    print("OK")
