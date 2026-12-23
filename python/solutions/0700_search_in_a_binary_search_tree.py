"""
Subtree rooted at node with given value, or None.
Approach: walk BST by comparison.
Time: O(h). Space: O(1).
"""
from collections import deque
from typing import Optional
class TreeNode:
    def __init__(self,val=0,left=None,right=None): self.val,self.left,self.right=val,left,right
def build(v):
    if not v: return None
    root=TreeNode(v[0]);q=deque([root]);i=1
    while q and i<len(v):
        n=q.popleft()
        for side in ("left","right"):
            if i<len(v) and v[i] is not None:
                c=TreeNode(v[i]);setattr(n,side,c);q.append(c)
            i+=1
    return root
def vals(root):
    if not root: return []
    out=[];q=deque([root])
    while q:
        n=q.popleft()
        if n is None: out.append(None)
        else: out.append(n.val);q+=[n.left,n.right]
    while out and out[-1] is None: out.pop()
    return out
class Solution:
    def searchBST(self, root: Optional[TreeNode], val: int) -> Optional[TreeNode]:
        while root and root.val!=val:
            root=root.left if val<root.val else root.right
        return root
if __name__=="__main__":
    s=Solution()
    assert vals(s.searchBST(build([4,2,7,1,3]),2))==[2,1,3]
    assert vals(s.searchBST(build([4,2,7,1,3]),5))==[]
    print("OK")
