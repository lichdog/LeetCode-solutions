"""
Does a string of space-separated words follow the given letter
pattern, with a bijection between letters and words?
Approach: check both mapping directions while scanning in parallel.
Time: O(n) in the length of the string. Space: O(distinct words).
"""


class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        words = s.split()
        if len(words) != len(pattern):
            return False
        letter_to_word, word_to_letter = {}, {}
        for ch, word in zip(pattern, words):
            if letter_to_word.setdefault(ch, word) != word:
                return False
            if word_to_letter.setdefault(word, ch) != ch:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.wordPattern("abba", "dog cat cat dog") is True
    assert sol.wordPattern("abba", "dog cat cat fish") is False
    assert sol.wordPattern("aaaa", "dog cat cat dog") is False
    print("OK")
