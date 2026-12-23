"""
Count ways to write n as a sum of consecutive positive integers.
Approach: for each length k, check the implied first term is a positive
integer.
Time: O(sqrt n). Space: O(1).
"""


class Solution:
    def consecutiveNumbersSum(self, n: int) -> int:
        ans, k = 0, 1
        while k*(k-1)//2 < n:
            if (n - k*(k-1)//2) % k == 0:
                ans += 1
            k += 1
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.consecutiveNumbersSum(5) == 2
    assert s.consecutiveNumbersSum(9) == 3
    assert s.consecutiveNumbersSum(15) == 4
    print("OK")
