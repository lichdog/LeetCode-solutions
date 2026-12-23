"""
Return the product of the decimal digits of n minus their sum.
Approach: peel digits off with divmod, accumulating both values.
Time: O(digits). Space: O(1).
"""


class Solution:
    def subtractProductAndSum(self, n: int) -> int:
        product = 1
        total = 0
        while n:
            n, digit = divmod(n, 10)
            product *= digit
            total += digit
        return product - total


if __name__ == "__main__":
    sol = Solution()
    assert sol.subtractProductAndSum(234) == 15
    assert sol.subtractProductAndSum(4421) == 21
    print("OK")
