"""
Minimum difference between values of any two BST nodes.
Approach: inorder traversal is sorted; compare neighbours.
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
    def minDiffInBST(self, root: Optional[TreeNode]) -> int:
        prev=None; best=float("inf"); stack=[]; n=root
        while stack or n:
            while n: stack.append(n); n=n.left
            n=stack.pop()
            if prev is not None: best=min(best,n.val-prev)
            prev=n.val; n=n.right
        return best
if __name__=="__main__":
    s=Solution()
    assert s.minDiffInBST(build([4,2,6,1,3]))==1
    assert s.minDiffInBST(build([1,0,48,None,None,12,49]))==1
    print("OK")
