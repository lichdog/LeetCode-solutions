"""
Reverse only the vowels of a string, leaving consonants in place.
Approach: two pointers swap vowels found from opposite ends.
Time: O(n). Space: O(n).
"""


class Solution:
    def reverseVowels(self, s: str) -> str:
        chars = list(s)
        vowels = set("aeiouAEIOU")
        lo, hi = 0, len(chars) - 1
        while lo < hi:
            while lo < hi and chars[lo] not in vowels:
                lo += 1
            while lo < hi and chars[hi] not in vowels:
                hi -= 1
            chars[lo], chars[hi] = chars[hi], chars[lo]
            lo += 1
            hi -= 1
        return "".join(chars)


if __name__ == "__main__":
    sol = Solution()
    assert sol.reverseVowels("IceCreAm") == "AceCreIm"
    assert sol.reverseVowels("leetcode") == "leotcede"
    print("OK")
