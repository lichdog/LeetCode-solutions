"""
Replace each cell by floor average of itself and existing neighbours.
Approach: sum the clipped 3x3 window per cell.
Time: O(mn). Space: O(mn) for output.
"""
from typing import List

class Solution:
    def imageSmoother(self, img: List[List[int]]) -> List[List[int]]:
        m,n=len(img),len(img[0]); out=[[0]*n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                vals=[img[a][b] for a in range(max(0,i-1),min(m,i+2)) for b in range(max(0,j-1),min(n,j+2))]
                out[i][j]=sum(vals)//len(vals)
        return out

if __name__=="__main__":
    s=Solution()
    assert s.imageSmoother([[1,1,1],[1,0,1],[1,1,1]])==[[0,0,0],[0,0,0],[0,0,0]]
    assert s.imageSmoother([[100,200,100],[200,50,200],[100,200,100]])==[[137,141,137],[141,138,141],[137,141,137]]
    print("OK")
