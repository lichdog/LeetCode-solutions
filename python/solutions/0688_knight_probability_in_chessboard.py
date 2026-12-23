"""
Probability knight stays on n x n board after k random moves.
Approach: DP over positions, spreading probability to 8 moves.
Time: O(k n^2). Space: O(n^2).
"""
class Solution:
    def knightProbability(self, n: int, k: int, row: int, column: int) -> float:
        dp=[[0.0]*n for _ in range(n)]; dp[row][column]=1.0
        moves=[(2,1),(2,-1),(-2,1),(-2,-1),(1,2),(1,-2),(-1,2),(-1,-2)]
        for _ in range(k):
            nxt=[[0.0]*n for _ in range(n)]
            for i in range(n):
                for j in range(n):
                    if dp[i][j]:
                        for di,dj in moves:
                            a,b=i+di,j+dj
                            if 0<=a<n and 0<=b<n: nxt[a][b]+=dp[i][j]/8
            dp=nxt
        return sum(sum(r) for r in dp)
if __name__=="__main__":
    s=Solution()
    assert abs(s.knightProbability(3,2,0,0)-0.0625)<1e-9
    assert s.knightProbability(1,0,0,0)==1.0
    print("OK")
