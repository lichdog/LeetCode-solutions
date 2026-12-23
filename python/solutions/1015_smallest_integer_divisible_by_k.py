"""
Length of the smallest all-ones number divisible by k, or -1.
Approach: iterate remainders of repunits; a repeat means impossible, 0 means done.
Time: O(k). Space: O(k).
"""


class Solution:
    def smallestRepunitDivByK(self, k: int) -> int:
        if k % 2 == 0 or k % 5 == 0:
            return -1
        remainder = length = 0
        seen = set()
        while remainder not in seen:
            seen.add(remainder)
            remainder = (remainder * 10 + 1) % k
            length += 1
            if remainder == 0:
                return length
        return -1


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestRepunitDivByK(1) == 1
    assert sol.smallestRepunitDivByK(2) == -1
    assert sol.smallestRepunitDivByK(3) == 3
    print("OK")
