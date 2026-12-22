"""
Check whether a string fully matches a pattern with '?' and '*' wildcards.
Approach: greedy scan; on mismatch after a '*', backtrack so the star consumes one more character.
Time: O(m*n) worst case. Space: O(1).
"""


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        i = j = 0
        star = -1
        mark = 0
        while i < len(s):
            if j < len(p) and (p[j] == "?" or p[j] == s[i]):
                i += 1
                j += 1
            elif j < len(p) and p[j] == "*":
                star = j
                mark = i
                j += 1
            elif star != -1:
                j = star + 1
                mark += 1
                i = mark
            else:
                return False
        while j < len(p) and p[j] == "*":
            j += 1
        return j == len(p)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isMatch("aa", "a") is False
    assert sol.isMatch("aa", "*") is True
    assert sol.isMatch("cb", "?a") is False
    print("OK")
