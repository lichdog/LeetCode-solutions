"""
Summary: Count the set bits in a positive integer.
Approach: Repeatedly clear the lowest set bit with n &= n - 1; the number
of steps equals the population count.
Complexity: O(popcount) time, O(1) space.
"""

class Solution:
    def hammingWeight(self, n: int) -> int:
        count = 0
        while n:
            n &= n - 1
            count += 1
        return count

if __name__ == "__main__":
    s = Solution()
    assert s.hammingWeight(11) == 3
    assert s.hammingWeight(128) == 1
    assert s.hammingWeight(2147483645) == 30
    print("OK")
