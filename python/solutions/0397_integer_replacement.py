"""
Fewest steps to reach 1, halving even numbers and nudging odd ones by one.
Approach: greedy on odd numbers - move toward a multiple of four, except the
small case n == 3 where stepping down wins.
Time: O(log n). Space: O(1).
"""


class Solution:
    def integerReplacement(self, n: int) -> int:
        steps = 0
        while n > 1:
            if n % 2 == 0:
                n //= 2
            elif n == 3 or n % 4 == 1:
                n -= 1
            else:
                n += 1
            steps += 1
        return steps


if __name__ == "__main__":
    sol = Solution()
    assert sol.integerReplacement(8) == 3
    assert sol.integerReplacement(7) == 4
    assert sol.integerReplacement(4) == 2
    print("OK")
