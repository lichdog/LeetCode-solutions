"""
Summary: Longest string that is a subsequence of exactly one of two strings,
or -1 if none exists.
Approach: If the strings differ, the longer one itself qualifies; if equal,
every subsequence is common to both.
Time: O(n). Space: O(1).
"""


class Solution:
    def findLUSlength(self, a: str, b: str) -> int:
        return -1 if a == b else max(len(a), len(b))


if __name__ == "__main__":
    s = Solution()
    assert s.findLUSlength("aba", "cdc") == 3
    assert s.findLUSlength("aaa", "bbb") == 3
    assert s.findLUSlength("aaa", "aaa") == -1
    print("OK")
