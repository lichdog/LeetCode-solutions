"""
Maximum number of vowels in any length-k substring.
Approach: sliding window vowel count.
Time: O(n). Space: O(1).
"""


class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = set("aeiou")
        window = sum(c in vowels for c in s[:k])
        best = window
        for i in range(k, len(s)):
            window += (s[i] in vowels) - (s[i - k] in vowels)
            best = max(best, window)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxVowels("abciiidef", 3) == 3
    assert s.maxVowels("aeiou", 2) == 2
    assert s.maxVowels("leetcode", 3) == 2
    assert s.maxVowels("rhythms", 4) == 0
    assert s.maxVowels("tryhard", 4) == 1
    print("OK")
