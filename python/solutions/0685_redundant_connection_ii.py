"""
Extra directed edge to remove so the graph is a rooted tree.
Approach: handle node with two parents as candidates, then union-find cycle check.
Time: O(n alpha(n)). Space: O(n).
"""
from typing import List

class Solution:
    def findRedundantDirectedConnection(self, edges: List[List[int]]) -> List[int]:
        parent={}
        cand1=cand2=None
        for a,b in edges:
            if b in parent:
                cand1=[parent[b],b]; cand2=[a,b]
            else: parent[b]=a
        uf=list(range(len(edges)+1))
        def find(x):
            while uf[x]!=x: uf[x]=uf[uf[x]]; x=uf[x]
            return x
        for a,b in edges:
            if cand2 and [a,b]==cand2: continue
            ra,rb=find(a),find(b)
            if ra==rb: return cand1 if cand1 else [a,b]
            uf[rb]=ra
        return cand2

if __name__=="__main__":
    s=Solution()
    assert s.findRedundantDirectedConnection([[1,2],[1,3],[2,3]])==[2,3]
    assert s.findRedundantDirectedConnection([[1,2],[2,3],[3,4],[4,1],[1,5]])==[4,1]
    print("OK")
