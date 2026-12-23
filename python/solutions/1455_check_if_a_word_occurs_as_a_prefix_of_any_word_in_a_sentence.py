"""
1-based index of the first word starting with the search word, else -1.
Approach: scan the words in order.
Time: O(n). Space: O(n).
"""


class Solution:
    def isPrefixOfWord(self, sentence: str, searchWord: str) -> int:
        for i, word in enumerate(sentence.split(), 1):
            if word.startswith(searchWord):
                return i
        return -1


if __name__ == "__main__":
    s = Solution()
    assert s.isPrefixOfWord("i love eating burger", "burg") == 4
    assert s.isPrefixOfWord("this problem is an easy problem", "pro") == 2
    assert s.isPrefixOfWord("i am tired", "you") == -1
    print("OK")
