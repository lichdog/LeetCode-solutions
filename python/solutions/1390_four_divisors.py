"""
Sum of divisors of those numbers that have exactly four divisors.
Approach: enumerate divisor pairs up to sqrt(n) per number.
Time: O(n sqrt(max)). Space: O(1).
"""
from typing import List


class Solution:
    def sumFourDivisors(self, nums: List[int]) -> int:
        total = 0
        for n in nums:
            divisors = []
            d = 1
            while d * d <= n:
                if n % d == 0:
                    divisors.append(d)
                    if d * d != n:
                        divisors.append(n // d)
                d += 1
            if len(divisors) == 4:
                total += sum(divisors)
        return total


if __name__ == "__main__":
    s = Solution()
    assert s.sumFourDivisors([21, 4, 7]) == 32
    assert s.sumFourDivisors([21, 21]) == 64
    assert s.sumFourDivisors([1, 2, 3, 4, 5]) == 0
    print("OK")
