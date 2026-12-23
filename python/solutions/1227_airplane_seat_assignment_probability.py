"""
n passengers board in order; the first picks a seat uniformly at random,
each later passenger takes their own seat if free, otherwise a random
free seat. Probability the last passenger gets their own seat.
Approach: by symmetry the last passenger's seat is equally likely to be
taken by the first passenger or left for them, giving 1 for n=1 and
1/2 otherwise.
Time: O(1). Space: O(1).
"""


class Solution:
    def nthPersonGetsNthSeat(self, n: int) -> float:
        return 1.0 if n == 1 else 0.5


if __name__ == "__main__":
    sol = Solution()
    assert sol.nthPersonGetsNthSeat(1) == 1.0
    assert sol.nthPersonGetsNthSeat(2) == 0.5
    print("OK")
