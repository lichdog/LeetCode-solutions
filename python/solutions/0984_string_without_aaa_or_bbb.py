"""
A string with a copies of 'a' and b of 'b' containing neither 'aaa' nor 'bbb'.
Approach: greedily emit the letter with more remaining, capping runs at two.
Time: O(a + b). Space: O(a + b).
"""


class Solution:
    def strWithout3a3b(self, a: int, b: int) -> str:
        out = []
        while a or b:
            if len(out) >= 2 and out[-1] == out[-2]:
                ch = 'b' if out[-1] == 'a' else 'a'
            else:
                ch = 'a' if a >= b else 'b'
            out.append(ch)
            if ch == 'a':
                a -= 1
            else:
                b -= 1
        return ''.join(out)


if __name__ == "__main__":
    sol = Solution()
    for a, b in ((1, 2), (4, 1)):
        s = sol.strWithout3a3b(a, b)
        assert s.count('a') == a and s.count('b') == b
        assert 'aaa' not in s and 'bbb' not in s
    print("OK")
