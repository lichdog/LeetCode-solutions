"""
Prison cell occupancy after n days; interior cells follow neighbour equality, ends become empty.
Approach: simulate, detecting a repeated state to skip whole cycles.
Time: O(min(n, 2^8) * 8). Space: O(2^8).
"""
from typing import List


class Solution:
    def prisonAfterNDays(self, cells: List[int], n: int) -> List[int]:
        seen = {}
        state = tuple(cells)
        while n:
            if state in seen:
                cycle = seen[state] - n
                if cycle:
                    n %= cycle
                    if n == 0:
                        break
            seen[state] = n
            state = tuple([0] + [1 if state[i - 1] == state[i + 1] else 0 for i in range(1, 7)] + [0])
            n -= 1
        return list(state)


if __name__ == "__main__":
    sol = Solution()
    assert sol.prisonAfterNDays([0, 1, 0, 1, 1, 0, 0, 1], 7) == [0, 0, 1, 1, 0, 0, 0, 0]
    assert sol.prisonAfterNDays([1, 0, 0, 1, 0, 0, 1, 0], 1000000000) == [0, 0, 1, 1, 1, 1, 1, 0]
    print("OK")
