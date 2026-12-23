"""
Compare two strings where '#' deletes the previous character.
Approach: build each final string with a stack.
Time: O(n). Space: O(n).
"""


class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        def build(x):
            out = []
            for c in x:
                if c == "#":
                    if out:
                        out.pop()
                else:
                    out.append(c)
            return "".join(out)
        return build(s) == build(t)


if __name__ == "__main__":
    s = Solution()
    assert s.backspaceCompare("ab#c", "ad#c") is True
    assert s.backspaceCompare("ab##", "c#d#") is True
    assert s.backspaceCompare("a#c", "b") is False
    print("OK")
