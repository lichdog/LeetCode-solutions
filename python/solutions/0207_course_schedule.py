"""
207. Course Schedule (Medium) - Graph General
Summary: Can all courses be finished given prerequisite pairs?
Approach: Kahn topological sort: repeatedly remove zero indegree
nodes; possible iff every node is removed (no cycle remains).
Complexity: O(V+E) time, O(V+E) space.
"""
from typing import List
from collections import defaultdict, deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        graph = defaultdict(list)
        indeg = [0] * numCourses
        for course, pre in prerequisites:
            graph[pre].append(course)
            indeg[course] += 1
        q = deque(i for i in range(numCourses) if indeg[i] == 0)
        done = 0
        while q:
            cur = q.popleft()
            done += 1
            for nb in graph[cur]:
                indeg[nb] -= 1
                if indeg[nb] == 0:
                    q.append(nb)
        return done == numCourses

if __name__ == "__main__":
    s = Solution()
    assert s.canFinish(2, [[1,0]]) is True
    assert s.canFinish(2, [[1,0],[0,1]]) is False
    print("OK")
