"""
Steps to reduce a binary number to 1: halve if even, add 1 if odd.
Approach: scan bits right to left with a carry from odd additions.
Time: O(n). Space: O(1).
"""


class Solution:
    def numSteps(self, s: str) -> int:
        steps = carry = 0
        for bit in reversed(s[1:]):
            if int(bit) + carry == 1:  # odd: add 1 (2 steps incl. halving), carry on
                steps += 2
                carry = 1
            else:
                steps += 1
        return steps + carry


if __name__ == "__main__":
    s = Solution()
    assert s.numSteps("1101") == 6
    assert s.numSteps("10") == 1
    assert s.numSteps("1") == 0
    print("OK")
