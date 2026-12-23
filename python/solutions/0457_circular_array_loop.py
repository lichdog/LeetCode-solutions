"""
Whether jumping by nums[i] steps (wrapping around) can loop forever moving
in one direction with cycle length above one.
Approach: follow jumps from each start marking the current path with a stamp;
revisiting a stamped node in the same direction is a valid loop, while a
direction change or self-jump kills the path.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def circularArrayLoop(self, nums: List[int]) -> bool:
        n = len(nums)
        stamp = [0] * n
        for start in range(n):
            if stamp[start]:
                continue
            mark = start + 1
            node = start
            while stamp[node] == 0 and (nums[node] > 0) == (nums[start] > 0):
                stamp[node] = mark
                nxt = (node + nums[node]) % n
                if nxt == node:
                    break
                node = nxt
                if stamp[node] == mark:
                    return True
        return False


if __name__ == "__main__":
    sol = Solution()
    assert sol.circularArrayLoop([2, -1, 1, 2, 2]) is True
    assert sol.circularArrayLoop([-1, -2, -3, -4, -5, 6]) is False
    assert sol.circularArrayLoop([1, -1, 5, 1, 4]) is True
    print("OK")
