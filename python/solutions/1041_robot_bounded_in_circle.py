"""
Whether repeating the instruction sequence (go straight, turn left, turn right) keeps the robot in a bounded circle.
Approach: simulate once; bounded unless it ends displaced and facing the original direction.
Time: O(n). Space: O(1).
"""


class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        x = y = 0
        dx, dy = 0, 1
        for ch in instructions:
            if ch == 'G':
                x += dx
                y += dy
            elif ch == 'L':
                dx, dy = -dy, dx
            else:
                dx, dy = dy, -dx
        return (x, y) == (0, 0) or (dx, dy) != (0, 1)


if __name__ == "__main__":
    sol = Solution()
    assert sol.isRobotBounded("GGLLGG") is True
    assert sol.isRobotBounded("GG") is False
    assert sol.isRobotBounded("GL") is True
    print("OK")
