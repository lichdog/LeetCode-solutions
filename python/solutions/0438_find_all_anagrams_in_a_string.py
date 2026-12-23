"""
Starting indices of every anagram of p inside s.
Approach: sliding window of p's length with letter counts, compared against
p's counts at each step.
Time: O(n * alphabet) worst case for the comparison, O(n) with a match tally.
Space: O(alphabet).
"""
from collections import Counter
from typing import List


class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        if len(p) > len(s):
            return []
        need = Counter(p)
        window = Counter(s[:len(p)])
        out = [0] if window == need else []
        for i in range(len(p), len(s)):
            window[s[i]] += 1
            leaving = s[i - len(p)]
            window[leaving] -= 1
            if window[leaving] == 0:
                del window[leaving]
            if window == need:
                out.append(i - len(p) + 1)
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.findAnagrams("cbaebabacd", "abc") == [0, 6]
    assert sol.findAnagrams("abab", "ab") == [0, 1, 2]
    print("OK")
