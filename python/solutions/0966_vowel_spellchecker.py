"""
Correct each query by exact match, else case-insensitive match, else match ignoring which vowels appear; earliest wordlist entry wins ties.
Approach: three lookup tables built in order, keeping first entries.
Time: O(total length). Space: O(total length).
"""
from typing import List


class Solution:
    def spellchecker(self, wordlist: List[str], queries: List[str]) -> List[str]:
        def devowel(w):
            return ''.join('*' if c in 'aeiou' else c for c in w.lower())

        exact = set(wordlist)
        by_case, by_vowel = {}, {}
        for w in wordlist:
            by_case.setdefault(w.lower(), w)
            by_vowel.setdefault(devowel(w), w)
        out = []
        for q in queries:
            if q in exact:
                out.append(q)
            elif q.lower() in by_case:
                out.append(by_case[q.lower()])
            else:
                out.append(by_vowel.get(devowel(q), ""))
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.spellchecker(
        ["KiTe", "kite", "hare", "Hare"],
        ["kite", "Kite", "KiTe", "Hare", "HARE", "Hear", "hear", "keti", "keet", "keto"],
    ) == ["kite", "KiTe", "KiTe", "Hare", "hare", "", "", "KiTe", "", "KiTe"]
    assert sol.spellchecker(["yellow"], ["YellOw"]) == ["yellow"]
    print("OK")
