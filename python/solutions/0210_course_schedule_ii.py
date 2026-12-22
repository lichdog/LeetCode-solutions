"""
210. Course Schedule II (Medium) - Graph General
Summary: Return an order to take all courses, or empty if impossible.
Approach: Kahn topological sort, recording nodes as indegree hits zero;
if fewer than numCourses recorded there is a cycle.
Complexity: O(V+E) time, O(V+E) space.
"""
from typing import List
from collections import defaultdict, deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        indeg = [0] * numCourses
        for course, pre in prerequisites:
            graph[pre].append(course)
            indeg[course] += 1
        q = deque(i for i in range(numCourses) if indeg[i] == 0)
        order = []
        while q:
            cur = q.popleft()
            order.append(cur)
            for nb in graph[cur]:
                indeg[nb] -= 1
                if indeg[nb] == 0:
                    q.append(nb)
        return order if len(order) == numCourses else []

if __name__ == "__main__":
    s = Solution()
    assert s.findOrder(2, [[1,0]]) == [0,1]
    r = s.findOrder(4, [[1,0],[2,0],[3,1],[3,2]])
    assert r in ([0,1,2,3],[0,2,1,3]), r
    assert s.findOrder(1, []) == [0]
    assert s.findOrder(2, [[1,0],[0,1]]) == []
    print("OK")
