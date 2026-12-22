"""
Use every ticket exactly once from JFK, choosing the lexicographically smallest route.
Approach: Hierholzer's algorithm on the directed multigraph, always taking the smallest remaining destination and recording airports in postorder.
Time: O(e log e). Space: O(e).
"""
from collections import defaultdict
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        graph = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            graph[src].append(dst)
        route = []

        def dfs(airport):
            while graph[airport]:
                dfs(graph[airport].pop())
            route.append(airport)

        dfs("JFK")
        return route[::-1]


if __name__ == "__main__":
    sol = Solution()
    assert sol.findItinerary([["MUC", "LHR"], ["JFK", "MUC"],
                              ["SFO", "SJC"], ["LHR", "SFO"]]) == \
        ["JFK", "MUC", "LHR", "SFO", "SJC"]
    assert sol.findItinerary([["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"],
                              ["ATL", "JFK"], ["ATL", "SFO"]]) == \
        ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]
    print("OK")
