"""
Each booking adds a number of seats to every flight in a 1-based range;
return the total seats booked on each of the n flights.
Approach: difference array: add at the range start, subtract just past
the range end, then take a prefix sum.
Time: O(n + bookings). Space: O(n).
"""
from typing import List


class Solution:
    def corpFlightBookings(self, bookings: List[List[int]], n: int) -> List[int]:
        diff = [0] * (n + 1)
        for first, last, seats in bookings:
            diff[first - 1] += seats
            if last < n:
                diff[last] -= seats
        ans = []
        running = 0
        for i in range(n):
            running += diff[i]
            ans.append(running)
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.corpFlightBookings(
        [[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5) == [10, 55, 45, 25, 25]
    assert sol.corpFlightBookings([[1, 2, 10], [2, 2, 15]], 2) == [10, 25]
    print("OK")
