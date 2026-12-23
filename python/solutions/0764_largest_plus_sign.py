"""
Largest axis-aligned plus of 1s avoiding mines; return its order.
Approach: DP arm lengths in four directions, take min per cell.
Time: O(n^2). Space: O(n^2).
"""
from typing import List
class Solution:
    def orderOfLargestPlusSign(self, n: int, mines: List[List[int]]) -> int:
        blocked={tuple(m) for m in mines}
        up=[[0]*n for _ in range(n)]; left=[[0]*n for _ in range(n)]
        down=[[0]*n for _ in range(n)]; right=[[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if (i,j) not in blocked:
                    up[i][j]=1+(up[i-1][j] if i else 0)
                    left[i][j]=1+(left[i][j-1] if j else 0)
                a,b=n-1-i,n-1-j
                if (a,b) not in blocked:
                    down[a][b]=1+(down[a+1][b] if a+1<n else 0)
                    right[a][b]=1+(right[a][b+1] if b+1<n else 0)
        return max(min(up[i][j],down[i][j],left[i][j],right[i][j]) for i in range(n) for j in range(n))
if __name__=="__main__":
    s=Solution()
    assert s.orderOfLargestPlusSign(5,[[4,2]])==2
    assert s.orderOfLargestPlusSign(1,[])==1
    assert s.orderOfLargestPlusSign(2,[[0,0]])==1
    print("OK")
