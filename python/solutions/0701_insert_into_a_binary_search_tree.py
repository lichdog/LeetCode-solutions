"""
Insert a new value as a leaf in a BST.
Approach: descend to the empty slot dictated by comparisons.
Time: O(h). Space: O(1).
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
def vals(root):
    out=[];q=deque([root])
    while q:
        n=q.popleft()
        if n is None: out.append(None)
        else: out.append(n.val);q+=[n.left,n.right]
    while out and out[-1] is None: out.pop()
    return out
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        if not root: return TreeNode(val)
        n=root
        while True:
            if val<n.val:
                if not n.left: n.left=TreeNode(val); return root
                n=n.left
            else:
                if not n.right: n.right=TreeNode(val); return root
                n=n.right
if __name__=="__main__":
    s=Solution()
    assert vals(s.insertIntoBST(build([4,2,7,1,3]),5))==[4,2,7,1,3,5]
    assert vals(s.insertIntoBST(build([40,20,60,10,30,50,70]),25))==[40,20,60,10,30,50,70,None,None,25]
    print("OK")
