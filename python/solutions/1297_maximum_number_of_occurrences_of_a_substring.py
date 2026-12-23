"""
Maximum occurrences of any substring whose length is between minSize
and maxSize and which contains at most maxLetters distinct letters.
Approach: only minSize substrings need counting, since any longer
qualifying substring contains a minSize one occurring at least as often
with no more distinct letters; tally those with a sliding window.
Time: O(n * alphabet). Space: O(n).
"""
from collections import Counter


class Solution:
    def maxFreq(self, s: str, maxLetters: int, minSize: int,
                maxSize: int) -> int:
        counts = Counter()
        window = Counter(s[:minSize])
        if len(window) <= maxLetters:
            counts[s[:minSize]] += 1
        for i in range(minSize, len(s)):
            window[s[i]] += 1
            window[s[i - minSize]] -= 1
            if window[s[i - minSize]] == 0:
                del window[s[i - minSize]]
            if len(window) <= maxLetters:
                counts[s[i - minSize + 1:i + 1]] += 1
        return max(counts.values(), default=0)


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxFreq("aababcaab", 2, 3, 4) == 2
    assert sol.maxFreq("aaaa", 1, 3, 3) == 2
    assert sol.maxFreq("aabcabcab", 2, 2, 3) == 3
    assert sol.maxFreq("abcde", 2, 3, 3) == 0
    print("OK")
