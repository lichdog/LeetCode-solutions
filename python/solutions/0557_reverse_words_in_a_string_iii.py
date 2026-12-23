"""
Summary: Reverse the characters of each word while keeping word order and
single spaces.
Approach: Split on spaces, reverse each word, rejoin.
Time: O(n). Space: O(n).
"""


class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join(word[::-1] for word in s.split(" "))


if __name__ == "__main__":
    s = Solution()
    assert s.reverseWords("Let's take LeetCode contest") ==         "s'teL ekat edoCteeL tsetnoc"
    assert s.reverseWords("Mr Ding") == "rM gniD"
    print("OK")
