"""
All strings toggling case of each letter independently.
Approach: backtracking over positions.
Time: O(n 2^letters). Space: O(n).
"""
from typing import List
class Solution:
    def letterCasePermutation(self, s: str) -> List[str]:
        ans=[]
        def dfs(i,cur):
            if i==len(s): ans.append("".join(cur)); return
            cur.append(s[i]); dfs(i+1,cur); cur.pop()
            if s[i].isalpha():
                cur.append(s[i].swapcase()); dfs(i+1,cur); cur.pop()
        dfs(0,[]); return ans
if __name__=="__main__":
    s=Solution()
    assert sorted(s.letterCasePermutation("a1b2"))==sorted(["a1b2","a1B2","A1b2","A1B2"])
    assert sorted(s.letterCasePermutation("3z4"))==sorted(["3z4","3Z4"])
    print("OK")
