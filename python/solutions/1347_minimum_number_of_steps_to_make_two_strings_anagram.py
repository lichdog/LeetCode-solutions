"""
Minimum single-character replacements to make t an anagram of s (equal length).
Approach: sum the per-letter surplus in t over s.
Time: O(n). Space: O(1) alphabet.
"""
from collections import Counter


class Solution:
    def minSteps(self, s: str, t: str) -> int:
        need = Counter(s)
        have = Counter(t)
        return sum(max(0, have[c] - need[c]) for c in have)


if __name__ == "__main__":
    s = Solution()
    assert s.minSteps("bab", "aba") == 1
    assert s.minSteps("leetcode", "practice") == 5
    assert s.minSteps("anagram", "mangaar") == 0
    print("OK")
