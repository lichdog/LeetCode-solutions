"""
Find starts where a substring is a concatenation of all given words,
each used exactly as many times as it appears, in any order.
Approach: for each offset modulo word length, slide a window of
word-sized chunks, maintaining chunk counts against the needed counts.
Time: O(n * word_len) worst-case scanning, effectively O(n) chunks.
Space: O(number of distinct words).
"""
from collections import Counter
from typing import List


class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
        if not s or not words:
            return []
        w = len(words[0])
        total = w * len(words)
        need = Counter(words)
        ans = []
        for offset in range(w):
            have = Counter()
            left = offset
            count = 0
            for right in range(offset, len(s) - w + 1, w):
                chunk = s[right:right + w]
                if chunk in need:
                    have[chunk] += 1
                    count += 1
                    while have[chunk] > need[chunk]:
                        have[s[left:left + w]] -= 1
                        count -= 1
                        left += w
                    if count == len(words):
                        ans.append(left)
                        have[s[left:left + w]] -= 1
                        count -= 1
                        left += w
                else:
                    have.clear()
                    count = 0
                    left = right + w
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.findSubstring("barfoothefoobarman", ["foo", "bar"])) == [0, 9]
    assert sol.findSubstring("wordgoodgoodgoodbestword",
                              ["word", "good", "best", "word"]) == []
    assert sorted(sol.findSubstring("barfoofoobarthefoobarman",
                                     ["bar", "foo", "the"])) == [6, 9, 12]
    print("OK")
