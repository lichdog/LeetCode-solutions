"""
Starting in room 0 with its keys, can every room be entered?
Approach: DFS/BFS following keys, then check all rooms were visited.
Time: O(V + E). Space: O(V).
"""
from typing import List


class Solution:
    def canVisitAllRooms(self, rooms: List[List[int]]) -> bool:
        seen = {0}; stack = [0]
        while stack:
            u = stack.pop()
            for v in rooms[u]:
                if v not in seen:
                    seen.add(v); stack.append(v)
        return len(seen) == len(rooms)


if __name__ == "__main__":
    s = Solution()
    assert s.canVisitAllRooms([[1],[2],[3],[]]) is True
    assert s.canVisitAllRooms([[1,3],[3,0,1],[2],[0]]) is False
    print("OK")
