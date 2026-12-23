"""
The n-th digit (1-indexed) of the endless sequence 123456789101112...
Approach: skip whole digit-length blocks, then locate the number and the
digit inside it.
Time: O(log n). Space: O(1).
"""


class Solution:
    def findNthDigit(self, n: int) -> int:
        length, count, start = 1, 9, 1
        while n > length * count:
            n -= length * count
            length += 1
            count *= 10
            start *= 10
        number = start + (n - 1) // length
        return int(str(number)[(n - 1) % length])


if __name__ == "__main__":
    sol = Solution()
    assert sol.findNthDigit(3) == 3
    assert sol.findNthDigit(11) == 0
    print("OK")
