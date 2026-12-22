"""
Reverse word order, collapsing runs of spaces to single separators.
Approach: split on whitespace (drops empties), reverse, join.
Time O(n), Space O(n).
"""
class Solution:
    def reverseWords(self, s: str) -> str:
        return " ".join(reversed(s.split()))
if __name__ == "__main__":
    s=Solution()
    assert s.reverseWords("the sky is blue")=="blue is sky the"
    assert s.reverseWords("  hello world  ")=="world hello"
    assert s.reverseWords("a good   example")=="example good a"
    print("OK")
