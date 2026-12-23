"""
Edge whose removal makes the graph a tree; last such in input order.
Approach: union-find; first edge joining already-connected nodes.
Time: O(n alpha(n)). Space: O(n).
"""
from typing import List

class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        parent=list(range(len(edges)+1))
        def find(x):
            while parent[x]!=x: parent[x]=parent[parent[x]]; x=parent[x]
            return x
        for a,b in edges:
            ra,rb=find(a),find(b)
            if ra==rb: return [a,b]
            parent[ra]=rb
        return []

if __name__=="__main__":
    s=Solution()
    assert s.findRedundantConnection([[1,2],[1,3],[2,3]])==[2,3]
    assert s.findRedundantConnection([[1,2],[2,3],[3,4],[1,4],[1,5]])==[1,4]
    print("OK")
