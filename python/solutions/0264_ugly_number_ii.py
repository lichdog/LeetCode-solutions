"""
The nth ugly number: a positive integer whose only prime factors
are 2, 3 and 5.
Approach: build the sequence in order, each term the smallest
unused multiple of 2, 3 or 5 of an earlier term (three pointers).
Time: O(n). Space: O(n).
"""


class Solution:
    def nthUglyNumber(self, n: int) -> int:
        ugly = [1] * n
        i2 = i3 = i5 = 0
        for i in range(1, n):
            nxt = min(ugly[i2] * 2, ugly[i3] * 3, ugly[i5] * 5)
            ugly[i] = nxt
            if nxt == ugly[i2] * 2:
                i2 += 1
            if nxt == ugly[i3] * 3:
                i3 += 1
            if nxt == ugly[i5] * 5:
                i5 += 1
        return ugly[-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.nthUglyNumber(10) == 12
    assert sol.nthUglyNumber(1) == 1
    print("OK")
