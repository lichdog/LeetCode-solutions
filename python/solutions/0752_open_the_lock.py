"""
Minimum wheel turns from 0000 to target avoiding deadends.
Approach: BFS over 4-digit states.
Time: O(10^4). Space: O(10^4).
"""
from collections import deque
from typing import List
class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        dead=set(deadends)
        if "0000" in dead: return -1
        q=deque([("0000",0)]); seen={"0000"}
        while q:
            cur,d=q.popleft()
            if cur==target: return d
            for i in range(4):
                for delta in (1,-1):
                    nxt=cur[:i]+str((int(cur[i])+delta)%10)+cur[i+1:]
                    if nxt not in seen and nxt not in dead:
                        seen.add(nxt); q.append((nxt,d+1))
        return -1
if __name__=="__main__":
    s=Solution()
    assert s.openLock(["0201","0101","0102","1212","2002"],"0202")==6
    assert s.openLock(["8888"],"0009")==1
    assert s.openLock(["8887","8889","8878","8898","8788","8988","7888","9888"],"8888")==-1
    print("OK")
