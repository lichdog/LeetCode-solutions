"""
Summary: Decide whether a positive integer equals the sum of its proper
divisors.
Approach: Enumerate divisor pairs up to the square root and sum them.
Time: O(sqrt(n)). Space: O(1).
"""


class Solution:
    def checkPerfectNumber(self, num: int) -> bool:
        if num <= 1:
            return False
        total = 1
        d = 2
        while d * d <= num:
            if num % d == 0:
                total += d
                if d * d != num:
                    total += num // d
            d += 1
        return total == num


if __name__ == "__main__":
    s = Solution()
    assert s.checkPerfectNumber(28) is True
    assert s.checkPerfectNumber(7) is False
    print("OK")
