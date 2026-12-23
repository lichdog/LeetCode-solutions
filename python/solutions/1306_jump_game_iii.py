"""
From a start index, jumping exactly arr[i] left or right, can we reach a 0?
Approach: DFS/BFS over indices, marking visited by negating values.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def canReach(self, arr: List[int], start: int) -> bool:
        stack = [start]
        while stack:
            i = stack.pop()
            if not (0 <= i < len(arr)) or arr[i] < 0:
                continue
            if arr[i] == 0:
                return True
            step = arr[i]
            arr[i] = -arr[i]
            stack += [i + step, i - step]
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.canReach([4, 2, 3, 0, 3, 1, 2], 5) is True
    assert s.canReach([4, 2, 3, 0, 3, 1, 2], 0) is True
    assert s.canReach([3, 0, 2, 1, 2], 2) is False
    print("OK")
