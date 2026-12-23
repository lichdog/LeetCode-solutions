"""
Second distinct minimum in a special tree where parents hold min of children.
Approach: DFS collecting values greater than root, take minimum.
Time: O(n). Space: O(h).
"""
from collections import deque
from typing import Optional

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
    def findSecondMinimumValue(self, root: Optional[TreeNode]) -> int:
        best=float("inf"); stack=[root]
        while stack:
            n=stack.pop()
            if not n: continue
            if root.val < n.val < best: best=n.val
            stack += [n.left,n.right]
        return -1 if best==float("inf") else best

if __name__=="__main__":
    s=Solution()
    assert s.findSecondMinimumValue(build([2,2,5,None,None,5,7]))==5
    assert s.findSecondMinimumValue(build([2,2,2]))==-1
    print("OK")
