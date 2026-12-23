"""
Longest string that tiles both given strings by repetition.
Approach: if str1+str2 equals str2+str1, the answer length is gcd of the lengths.
Time: O(n + m). Space: O(n + m).
"""
from math import gcd


class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        return str1[:gcd(len(str1), len(str2))]


if __name__ == "__main__":
    sol = Solution()
    assert sol.gcdOfStrings("ABCABC", "ABC") == "ABC"
    assert sol.gcdOfStrings("ABABAB", "ABAB") == "AB"
    assert sol.gcdOfStrings("LEET", "CODE") == ""
    print("OK")
