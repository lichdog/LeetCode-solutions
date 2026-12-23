"""
A length-n string where every character that appears does so an odd number
of times.
Approach: all 'a's if n is odd; otherwise n-1 'a's plus one 'b'.
Time: O(n). Space: O(n).
"""


class Solution:
    def generateTheString(self, n: int) -> str:
        return "a" * n if n % 2 else "a" * (n - 1) + "b"


if __name__ == "__main__":
    from collections import Counter
    s = Solution()
    for n in (4, 2, 7, 1):
        t = s.generateTheString(n)
        assert len(t) == n and all(c % 2 for c in Counter(t).values())
    print("OK")
