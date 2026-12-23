"""
Minutes until every employee hears the news, spread down the manager tree
with per-manager informing times.
Approach: DFS from the head accumulating inform times; take the max leaf.
Time: O(n). Space: O(n).
"""
from collections import defaultdict
from typing import List


class Solution:
    def numOfMinutes(self, n: int, headID: int, manager: List[int], informTime: List[int]) -> int:
        children = defaultdict(list)
        for emp, mgr in enumerate(manager):
            if mgr != -1:
                children[mgr].append(emp)
        def dfs(node):
            if not children[node]:
                return 0
            return informTime[node] + max(dfs(c) for c in children[node])
        return dfs(headID)


if __name__ == "__main__":
    s = Solution()
    assert s.numOfMinutes(1, 0, [-1], [0]) == 0
    assert s.numOfMinutes(6, 2, [2, 2, -1, 2, 2, 2], [0, 0, 1, 0, 0, 0]) == 1
    assert s.numOfMinutes(7, 6, [1, 2, 3, 4, 5, 6, -1], [0, 6, 5, 4, 3, 2, 1]) == 21
    print("OK")
