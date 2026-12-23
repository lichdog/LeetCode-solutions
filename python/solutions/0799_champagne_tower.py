"""
Amount in a given glass after pouring into top of pyramid.
Approach: simulate overflow row by row, cap answer at 1.
Time: O(row^2). Space: O(row).
"""
class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
        row=[float(poured)]
        for _ in range(query_row):
            nxt=[0.0]*(len(row)+1)
            for i,amt in enumerate(row):
                excess=max(0.0,amt-1)/2
                nxt[i]+=excess; nxt[i+1]+=excess
            row=nxt
        return min(1.0,row[query_glass])
if __name__=="__main__":
    s=Solution()
    assert s.champagneTower(1,1,1)==0.0
    assert s.champagneTower(2,1,1)==0.5
    assert s.champagneTower(100,2,1)==1.0
    print("OK")
