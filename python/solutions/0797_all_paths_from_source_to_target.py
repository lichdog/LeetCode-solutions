"""
All paths from node 0 to last node in a DAG.
Approach: DFS accumulating current path.
Time: O(paths * n). Space: O(n) plus output.
"""
from typing import List
class Solution:
    def allPathsSourceTarget(self, graph: List[List[int]]) -> List[List[int]]:
        ans=[]; target=len(graph)-1
        def dfs(u,path):
            if u==target: ans.append(list(path)); return
            for v in graph[u]: path.append(v); dfs(v,path); path.pop()
        dfs(0,[0]); return ans
if __name__=="__main__":
    s=Solution()
    assert s.allPathsSourceTarget([[1,2],[3],[3],[]])==[[0,1,3],[0,2,3]]
    assert sorted(s.allPathsSourceTarget([[4,3,1],[3,2,4],[3],[4],[]]))==sorted([[0,4],[0,3,4],[0,1,3,4],[0,1,2,3,4],[0,1,4]])
    print("OK")
