"""
Return roots of subtrees that occur more than once.
Approach: serialize each subtree post-order; record first repeat.
Time: O(n^2) worst for strings. Space: O(n^2).
"""
from collections import Counter
from typing import List, Optional

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def build(vals):
    if not vals: return None
    root=TreeNode(vals[0]); q=[root]; i=1
    while q and i<len(vals):
        n=q.pop(0)
        for side in ("left","right"):
            if i<len(vals) and vals[i] is not None:
                c=TreeNode(vals[i]); setattr(n,side,c); q.append(c)
            i+=1
    return root

class Solution:
    def findDuplicateSubtrees(self, root: Optional[TreeNode]) -> List[Optional[TreeNode]]:
        seen=Counter(); ans=[]
        def dfs(n):
            if not n: return "#"
            key=f"{n.val},{dfs(n.left)},{dfs(n.right)}"
            seen[key]+=1
            if seen[key]==2: ans.append(n)
            return key
        dfs(root); return ans

if __name__=="__main__":
    s=Solution()
    assert sorted(n.val for n in s.findDuplicateSubtrees(build([1,2,3,4,None,2,4,None,None,4])))==[2,4]
    assert [n.val for n in s.findDuplicateSubtrees(build([2,1,1]))]==[1]
    assert s.findDuplicateSubtrees(build([2,2,2,3,None,3,None])) and sorted(n.val for n in s.findDuplicateSubtrees(build([2,2,2,3,None,3,None])))==[2,3]
    print("OK")
