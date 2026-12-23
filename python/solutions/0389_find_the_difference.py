"""
The one extra letter added to a shuffled copy of a string.
Approach: XOR every character of both strings; matched pairs cancel out.
Time: O(n). Space: O(1).
"""


class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        acc = 0
        for ch in s + t:
            acc ^= ord(ch)
        return chr(acc)


if __name__ == "__main__":
    sol = Solution()
    assert sol.findTheDifference("abcd", "abcde") == "e"
    assert sol.findTheDifference("", "y") == "y"
    print("OK")
