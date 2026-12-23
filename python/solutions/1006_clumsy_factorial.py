"""
Evaluate n * (n-1) / (n-2) + (n-3) - ... with operators cycling *, /, +, - and truncating division.
Approach: process in blocks of four; each block after the first is subtracted as a whole except its + term.
Time: O(n). Space: O(1).
"""


class Solution:
    def clumsy(self, n: int) -> int:
        def block(x):
            # value of x * (x-1) / (x-2) truncated toward zero, handling short tails
            if x == 1:
                return 1
            if x == 2:
                return 2
            return x * (x - 1) // (x - 2)

        total = block(n)
        x = n - 3
        while x > 0:
            total += x  # the + term
            x -= 1
            if x > 0:
                total -= block(x)
                x -= 3
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.clumsy(4) == 7
    assert sol.clumsy(10) == 12
    print("OK")
