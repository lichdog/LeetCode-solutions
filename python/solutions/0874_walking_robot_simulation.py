"""
Simulate a robot turning and stepping on a grid with obstacles; return
the largest squared distance from the origin reached.
Approach: step one cell at a time, stopping before obstacles (hash set).
Time: O(total steps). Space: O(obstacles).
"""
from typing import List


class Solution:
    def robotSim(self, commands: List[int],
                 obstacles: List[List[int]]) -> int:
        blocked = {(x, y) for x, y in obstacles}
        dirs = [(0,1), (1,0), (0,-1), (-1,0)]
        x = y = d = ans = 0
        for cmd in commands:
            if cmd == -1:
                d = (d + 1) % 4
            elif cmd == -2:
                d = (d - 1) % 4
            else:
                for _ in range(cmd):
                    nx, ny = x + dirs[d][0], y + dirs[d][1]
                    if (nx, ny) in blocked:
                        break
                    x, y = nx, ny
                    ans = max(ans, x*x + y*y)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.robotSim([4,-1,3], []) == 25
    assert s.robotSim([4,-1,4,-2,4], [[2,4]]) == 65
    assert s.robotSim([6,-1,-1,6], []) == 36
    print("OK")
