"""
Insert a comma and optional decimal points into a parenthesised digit
string to form all valid coordinate pairs.
Approach: split at every position; generate all valid numbers per side
(no leading-zero or trailing-zero abuses) and combine.
Time: O(n^3). Space: O(n^2).
"""
from typing import List


class Solution:
    def ambiguousCoordinates(self, s: str) -> List[str]:
        digits = s[1:-1]

        def forms(t):
            out = []
            if t == "0" or not t.startswith("0"):
                out.append(t)
            for i in range(1, len(t)):
                left, right = t[:i], t[i:]
                if (left == "0" or not left.startswith("0")) and \
                        not right.endswith("0"):
                    out.append(left + "." + right)
            return out
        return [f"({a}, {b})" for i in range(1, len(digits))
                for a in forms(digits[:i]) for b in forms(digits[i:])]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.ambiguousCoordinates("(123)")) == sorted(
        ["(1, 23)", "(12, 3)", "(1, 2.3)", "(1.2, 3)"])
    assert sorted(s.ambiguousCoordinates("(00011)")) == sorted(
        ["(0.001, 1)", "(0, 0.011)"])
    print("OK")
