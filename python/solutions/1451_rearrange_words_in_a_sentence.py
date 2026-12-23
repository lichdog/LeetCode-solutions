"""
Sort the words of a sentence by length (stable for ties), capitalising the
first word and lowercasing the rest.
Approach: stable sort by length after lowercasing everything.
Time: O(n log n). Space: O(n).
"""


class Solution:
    def arrangeWords(self, text: str) -> str:
        words = sorted(text.lower().split(), key=len)
        return " ".join(words).capitalize()


if __name__ == "__main__":
    s = Solution()
    assert s.arrangeWords("Leetcode is cool") == "Is cool leetcode"
    assert s.arrangeWords("Keep calm and code on") == "On and keep calm code"
    assert s.arrangeWords("To be or not to be") == "To be or to be not"
    print("OK")
