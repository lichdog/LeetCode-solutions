"""
Render tree into a grid, root centred, children offset by half width.
Approach: compute height, allocate grid, place nodes recursively.
Time: O(2^h). Space: O(2^h).
"""
from collections import deque
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def build(v):
    root=TreeNode(v[0]); q=deque([root]); i=1
    while q and i<len(v):
        n=q.popleft()
        for side in ("left","right"):
            if i<len(v) and v[i] is not None:
                c=TreeNode(v[i]); setattr(n,side,c); q.append(c)
            i+=1
    return root

class Solution:
    def printTree(self, root: Optional[TreeNode]) -> List[List[str]]:
        def height(n): return 0 if not n else 1+max(height(n.left),height(n.right))
        h=height(root); w=2**h-1
        grid=[[""]*w for _ in range(h)]
        def place(n,r,c,off):
            if not n: return
            grid[r][c]=str(n.val)
            place(n.left,r+1,c-off,off//2); place(n.right,r+1,c+off,off//2)
        place(root,0,(w-1)//2,(w+1)//4)
        return grid

if __name__=="__main__":
    s=Solution()
    assert s.printTree(build([1,2]))==[["","1",""],["2","",""]]
    assert s.printTree(build([1,2,3,None,4]))==[["","","","1","","",""],["","2","","","","3",""],["","","4","","","",""]]
    print("OK")
