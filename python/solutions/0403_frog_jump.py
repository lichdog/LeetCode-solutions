"""
Can a frog cross a river, where each jump may differ from the previous jump
by at most one?
Approach: DP over stones keeping the set of jump sizes that can land there,
propagating k-1, k, k+1 forward.
Time: O(n^2). Space: O(n^2) worst case.
"""
from typing import List


class Solution:
    def canCross(self, stones: List[int]) -> bool:
        jumps = {s: set() for s in stones}
        jumps[stones[0]].add(0)
        for stone in stones:
            for k in jumps[stone]:
                for step in (k - 1, k, k + 1):
                    if step > 0 and stone + step in jumps:
                        jumps[stone + step].add(step)
        return bool(jumps[stones[-1]])


if __name__ == "__main__":
    sol = Solution()
    assert sol.canCross([0, 1, 3, 5, 6, 8, 12, 17]) is True
    assert sol.canCross([0, 1, 2, 3, 4, 8, 9, 11]) is False
    print("OK")
