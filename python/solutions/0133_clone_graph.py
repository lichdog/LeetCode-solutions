"""
133. Clone Graph (Medium) - Graph General
Summary: Deep-copy an undirected connected graph given one node.
Approach: DFS, memoising original id -> cloned node before recursing
into neighbours so cycles terminate and shared nodes stay shared.
Complexity: O(V+E) time, O(V) space.
"""
from typing import Optional

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if node is None:
            return None
        seen = {}
        def dfs(cur):
            if cur.val in seen:
                return seen[cur.val]
            copy = Node(cur.val)
            seen[cur.val] = copy
            copy.neighbors = [dfs(nb) for nb in cur.neighbors]
            return copy
        return dfs(node)

if __name__ == "__main__":
    def build(adj):
        nodes = [Node(i+1) for i in range(len(adj))]
        for i, nbs in enumerate(adj):
            nodes[i].neighbors = [nodes[j-1] for j in nbs]
        return nodes[0] if nodes else None
    def dump(start):
        if start is None:
            return []
        seen, order, stack = {}, [], [start]
        while stack:
            cur = stack.pop()
            if cur.val in seen:
                continue
            seen[cur.val] = cur
            order.append(cur)
            stack.extend(cur.neighbors)
        order.sort(key=lambda x: x.val)
        return [[nb.val for nb in n.neighbors] for n in order]
    s = Solution()
    orig = build([[2,4],[1,3],[2,4],[1,3]])
    clone = s.cloneGraph(orig)
    assert dump(clone) == [[2,4],[1,3],[2,4],[1,3]]
    assert clone is not orig
    assert dump(s.cloneGraph(build([[]]))) == [[]]
    assert s.cloneGraph(None) is None
    print("OK")
