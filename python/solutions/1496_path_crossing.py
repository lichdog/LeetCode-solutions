"""
Whether a walk (N/S/E/W steps) ever revisits a point.
Approach: track visited coordinates in a set.
Time: O(n). Space: O(n).
"""


class Solution:
    def isPathCrossing(self, path: str) -> bool:
        moves = {"N": (0, 1), "S": (0, -1), "E": (1, 0), "W": (-1, 0)}
        x = y = 0
        seen = {(0, 0)}
        for step in path:
            dx, dy = moves[step]
            x, y = x + dx, y + dy
            if (x, y) in seen:
                return True
            seen.add((x, y))
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.isPathCrossing("NES") is False
    assert s.isPathCrossing("NESWW") is True
    print("OK")
