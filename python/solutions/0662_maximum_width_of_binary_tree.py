"""
Widest level counting null gaps between end nodes.
Approach: BFS carrying heap-style positions, normalising per level.
Time: O(n). Space: O(w).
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
    def widthOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        best=0; q=deque([(root,0)])
        while q:
            first=q[0][1]; last=first
            for _ in range(len(q)):
                n,pos=q.popleft(); pos-=first; last=pos
                if n.left: q.append((n.left,2*pos))
                if n.right: q.append((n.right,2*pos+1))
            best=max(best,last+1)
        return best

if __name__=="__main__":
    s=Solution()
    assert s.widthOfBinaryTree(build([1,3,2,5,3,None,9]))==4
    assert s.widthOfBinaryTree(build([1,3,2,5,None,None,9,6,None,7]))==7
    assert s.widthOfBinaryTree(build([1,3,2,5]))==2
    print("OK")
