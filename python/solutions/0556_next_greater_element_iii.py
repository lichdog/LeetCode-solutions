"""
Summary: Smallest integer greater than n using exactly the same digits, or -1
if none or it exceeds 32-bit signed range.
Approach: Next permutation of the digit list: find the pivot, swap with the
smallest larger digit to its right, reverse the suffix.
Time: O(d). Space: O(d).
"""


class Solution:
    def nextGreaterElement(self, n: int) -> int:
        digits = list(str(n))
        i = len(digits) - 2
        while i >= 0 and digits[i] >= digits[i + 1]:
            i -= 1
        if i < 0:
            return -1
        j = len(digits) - 1
        while digits[j] <= digits[i]:
            j -= 1
        digits[i], digits[j] = digits[j], digits[i]
        digits[i + 1:] = reversed(digits[i + 1:])
        ans = int("".join(digits))
        return ans if ans <= 2 ** 31 - 1 else -1


if __name__ == "__main__":
    s = Solution()
    assert s.nextGreaterElement(12) == 21
    assert s.nextGreaterElement(21) == -1
    print("OK")
