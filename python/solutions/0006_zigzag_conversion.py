"""
Write text in a zigzag over a given number of rows, then read row by row.
Approach: simulate a cursor bouncing between top and bottom rows,
appending each character to its row bucket.
Time O(n), Space O(n).
"""
class Solution:
    def convert(self, s: str, numRows: int) -> str:
        if numRows==1 or numRows>=len(s): return s
        rows=[""]*numRows; r=0; step=1
        for ch in s:
            rows[r]+=ch
            if r==0: step=1
            elif r==numRows-1: step=-1
            r+=step
        return "".join(rows)
if __name__ == "__main__":
    s=Solution()
    assert s.convert("PAYPALISHIRING",3)=="PAHNAPLSIIGYIR"
    assert s.convert("PAYPALISHIRING",4)=="PINALSIGYAHRPI"
    assert s.convert("A",1)=="A"
    print("OK")
