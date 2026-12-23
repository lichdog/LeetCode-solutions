"""
Whether two distinct BST nodes sum to k.
Approach: DFS keeping seen values, look for complement.
Time: O(n). Space: O(n).
"""
from collections import deque
from typing import Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def build(vals):
    root=TreeNode(vals[0]); q=deque([root]); i=1
    while q and i<len(vals):
        n=q.popleft()
        for side in ("left","right"):
            if i<len(vals) and vals[i] is not None:
                c=TreeNode(vals[i]); setattr(n,side,c); q.append(c)
            i+=1
    return root

class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        seen=set(); stack=[root]
        while stack:
            n=stack.pop()
            if not n: continue
            if k-n.val in seen: return True
            seen.add(n.val); stack += [n.left, n.right]
        return False

if __name__=="__main__":
    s=Solution(); t=build([5,3,6,2,4,None,7])
    assert s.findTarget(t,9) is True
    assert s.findTarget(t,28) is False
    print("OK")
