"""
Whether allowed triples let bottom row build to a single block.
Approach: DFS row by row, memoising rows; generate next rows by backtracking.
Time: exponential worst. Space: O(n^2).
"""
from collections import defaultdict
from functools import lru_cache
from typing import List
class Solution:
    def pyramidTransition(self, bottom: str, allowed: List[str]) -> bool:
        trans=defaultdict(list)
        for a,b,c in allowed: trans[a+b].append(c)
        @lru_cache(maxsize=None)
        def can(row):
            if len(row)==1: return True
            def gen(i,cur):
                if i==len(row)-1: return can("".join(cur))
                for c in trans.get(row[i:i+2],[]):
                    if gen(i+1,cur+[c]): return True
                return False
            return gen(0,[])
        return can(bottom)
if __name__=="__main__":
    s=Solution()
    assert s.pyramidTransition("BCD",["BCC","CDE","CEA","FFF"]) is True
    assert s.pyramidTransition("AAAA",["AAB","AAC","BCD","BBE","DEF"]) is False
    print("OK")
