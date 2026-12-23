"""
Longest path (edges) where every node has the same value.
Approach: DFS returning longest downward same-value arm; combine arms.
Time: O(n). Space: O(h).
"""
from collections import deque
from typing import Optional
class TreeNode:
    def __init__(self,val=0,left=None,right=None): self.val,self.left,self.right=val,left,right
def build(v):
    root=TreeNode(v[0]);q=deque([root]);i=1
    while q and i<len(v):
        n=q.popleft()
        for side in ("left","right"):
            if i<len(v) and v[i] is not None:
                c=TreeNode(v[i]);setattr(n,side,c);q.append(c)
            i+=1
    return root
class Solution:
    def longestUnivaluePath(self, root: Optional[TreeNode]) -> int:
        best=0
        def dfs(n):
            nonlocal best
            if not n: return 0
            l=dfs(n.left); r=dfs(n.right)
            la=l+1 if n.left and n.left.val==n.val else 0
            ra=r+1 if n.right and n.right.val==n.val else 0
            best=max(best,la+ra)
            return max(la,ra)
        dfs(root); return best
if __name__=="__main__":
    s=Solution()
    assert s.longestUnivaluePath(build([5,4,5,1,1,5]))==2
    assert s.longestUnivaluePath(build([1,4,5,4,4,5]))==2
    print("OK")
