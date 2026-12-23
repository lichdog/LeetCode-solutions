"""
Answer prerequisite queries: is u a (transitive) prerequisite of v?
Approach: Floyd-style transitive closure over the course graph (bitsets),
processed in topological order.
Time: O(n * (n + e) / wordsize). Space: O(n^2 / wordsize).
"""
from collections import defaultdict, deque
from typing import List


class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]],
                            queries: List[List[int]]) -> List[bool]:
        graph = defaultdict(list)
        indegree = [0] * numCourses
        for a, b in prerequisites:
            graph[a].append(b)
            indegree[b] += 1
        reach = [0] * numCourses  # bitmask of ancestors
        queue = deque(i for i in range(numCourses) if indegree[i] == 0)
        while queue:
            u = queue.popleft()
            for v in graph[u]:
                reach[v] |= reach[u] | (1 << u)
                indegree[v] -= 1
                if indegree[v] == 0:
                    queue.append(v)
        return [bool(reach[v] >> u & 1) for u, v in queries]


if __name__ == "__main__":
    s = Solution()
    assert s.checkIfPrerequisite(2, [[1, 0]], [[0, 1], [1, 0]]) == [False, True]
    assert s.checkIfPrerequisite(2, [], [[1, 0], [0, 1]]) == [False, False]
    assert s.checkIfPrerequisite(3, [[1, 2], [1, 0], [2, 0]],
                                 [[1, 0], [1, 2], [2, 0]]) == [True, True, True]
    print("OK")
