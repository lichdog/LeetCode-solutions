"""
Longest substring that can become all one letter after at most k replacements.
Approach: sliding window; it is valid while its length minus the count of its
most frequent letter is at most k.
Time: O(n). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        counts = Counter()
        best = left = most = 0
        for right, ch in enumerate(s):
            counts[ch] += 1
            most = max(most, counts[ch])
            while right - left + 1 - most > k:
                counts[s[left]] -= 1
                left += 1
            best = max(best, right - left + 1)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.characterReplacement("ABAB", 2) == 4
    assert sol.characterReplacement("AABABBA", 1) == 4
    print("OK")
