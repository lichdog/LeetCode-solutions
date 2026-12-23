"""
Longest substring in which every character appears at least k times.
Approach: divide and conquer - any character rarer than k in the whole string
cannot be in the answer, so split on such characters and recurse.
Time: O(n * alphabet) worst case. Space: O(n).
"""
from collections import Counter


class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        if len(s) < k:
            return 0
        counts = Counter(s)
        for ch, c in counts.items():
            if c < k:
                return max(self.longestSubstring(part, k)
                           for part in s.split(ch))
        return len(s)


if __name__ == "__main__":
    sol = Solution()
    assert sol.longestSubstring("aaabb", 3) == 3
    assert sol.longestSubstring("ababbc", 2) == 5
    print("OK")
