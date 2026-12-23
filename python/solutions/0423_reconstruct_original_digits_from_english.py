"""
Recover the digits, in ascending order, from a shuffled jumble of their
English names.
Approach: unique letters identify zero, two, four, six, eight first; removing
their letters then exposes one, three, five, seven, nine in turn.
Time: O(n). Space: O(alphabet).
"""
from collections import Counter


class Solution:
    def originalDigits(self, s: str) -> str:
        counts = Counter(s)
        found = [0] * 10
        # (digit, distinguishing letter, full word) in a safe peeling order
        plan = [(0, "z", "zero"), (2, "w", "two"), (4, "u", "four"),
                (6, "x", "six"), (8, "g", "eight"), (1, "o", "one"),
                (3, "t", "three"), (5, "f", "five"), (7, "s", "seven"),
                (9, "i", "nine")]
        for digit, letter, word in plan:
            found[digit] = counts[letter]
            for ch in word:
                counts[ch] -= found[digit]
        return "".join(str(d) * found[d] for d in range(10))


if __name__ == "__main__":
    sol = Solution()
    assert sol.originalDigits("owoztneoer") == "012"
    assert sol.originalDigits("fviefuro") == "45"
    print("OK")
