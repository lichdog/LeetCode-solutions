"""
Minimum turns of a printer that prints one repeated character over a range.
Approach: interval DP; print s[i] alone or merge with a later equal char.
Time: O(n^3). Space: O(n^2).
"""
from functools import lru_cache

class Solution:
    def strangePrinter(self, s: str) -> int:
        t="".join(c for i,c in enumerate(s) if i==0 or c!=s[i-1])
        @lru_cache(maxsize=None)
        def dp(i,j):
            if i>j: return 0
            best=1+dp(i+1,j)
            for k in range(i+1,j+1):
                if t[k]==t[i]: best=min(best,dp(i,k-1)+dp(k+1,j))
            return best
        return dp(0,len(t)-1)

if __name__=="__main__":
    s=Solution()
    assert s.strangePrinter("aaabbb")==2
    assert s.strangePrinter("aba")==2
    print("OK")
