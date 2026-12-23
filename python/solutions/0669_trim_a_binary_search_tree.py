"""
Remove BST nodes outside [low, high], keeping valid structure.
Approach: recurse; splice in the appropriate child when out of range.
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

def vals(root):
    out=[]; q=deque([root])
    while q:
        n=q.popleft()
        if n is None: out.append(None)
        else: out.append(n.val); q += [n.left,n.right]
    while out and out[-1] is None: out.pop()
    return out

class Solution:
    def trimBST(self, root: Optional[TreeNode], low: int, high: int) -> Optional[TreeNode]:
        if not root: return None
        if root.val<low: return self.trimBST(root.right,low,high)
        if root.val>high: return self.trimBST(root.left,low,high)
        root.left=self.trimBST(root.left,low,high)
        root.right=self.trimBST(root.right,low,high)
        return root

if __name__=="__main__":
    s=Solution()
    assert vals(s.trimBST(build([1,None,2]),2,2))==[2]
    assert vals(s.trimBST(build([3,0,4,None,2,None,None,1]),1,3))==[3,2,None,1]
    print("OK")
