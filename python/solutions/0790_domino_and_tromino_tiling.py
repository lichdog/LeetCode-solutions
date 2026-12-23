"""
Ways to tile 2 x n board with dominoes and L-trominoes, mod 1e9+7.
Approach: DP f[n]=2f[n-1]+f[n-3] from profile states.
Time: O(n). Space: O(1).
"""
class Solution:
    def numTilings(self, n: int) -> int:
        MOD=10**9+7
        if n<=2: return n
        a,b,c=1,1,2
        for _ in range(3,n+1): a,b,c=b,c,(2*c+a)%MOD
        return c
if __name__=="__main__":
    s=Solution()
    assert s.numTilings(3)==5
    assert s.numTilings(1)==1
    print("OK")
