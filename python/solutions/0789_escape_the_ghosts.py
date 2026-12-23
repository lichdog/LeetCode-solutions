"""
Whether you can reach target before any ghost (Manhattan, equal speed).
Approach: compare Manhattan distances; ties go to ghosts.
Time: O(g). Space: O(1).
"""
from typing import List
class Solution:
    def escapeGhosts(self, ghosts: List[List[int]], target: List[int]) -> bool:
        mine=abs(target[0])+abs(target[1])
        return all(abs(g[0]-target[0])+abs(g[1]-target[1])>mine for g in ghosts)
if __name__=="__main__":
    s=Solution()
    assert s.escapeGhosts([[1,0],[0,3]],[0,1]) is True
    assert s.escapeGhosts([[1,0]],[2,0]) is False
    assert s.escapeGhosts([[2,0]],[1,0]) is False
    print("OK")
