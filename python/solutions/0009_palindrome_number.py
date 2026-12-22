"""
Summary: Decide whether a decimal integer reads the same forwards and back.
Approach: Reject negatives and trailing zeros, then reverse only the lower
half of the digits and compare with the remaining upper half.
Complexity: O(log10 n) time, O(1) space.
"""

class Solution:
    def isPalindrome(self, x: int) -> bool:
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        rev = 0
        while x > rev:
            rev = rev * 10 + x % 10
            x //= 10
        return x == rev or x == rev // 10

if __name__ == "__main__":
    s = Solution()
    assert s.isPalindrome(121) is True
    assert s.isPalindrome(-121) is False
    assert s.isPalindrome(10) is False
    print("OK")
