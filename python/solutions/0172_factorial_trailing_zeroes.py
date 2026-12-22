"""
Summary: Count trailing zeros in n factorial.
Approach: Each zero needs a factor 2 and 5; factors of 5 are scarcer, so
sum n//5 + n//25 + ... .
Complexity: O(log5 n) time, O(1) space.
"""

class Solution:
    def trailingZeroes(self, n: int) -> int:
        ans = 0
        while n:
            n //= 5
            ans += n
        return ans

if __name__ == "__main__":
    s = Solution()
    assert s.trailingZeroes(3) == 0
    assert s.trailingZeroes(5) == 1
    assert s.trailingZeroes(0) == 0
    print("OK")
