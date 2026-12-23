"""
Whether RX/XL swaps can turn start into end (L moves left, R right).
Approach: non-X sequences must match and positions respect direction.
Time: O(n). Space: O(n).
"""
class Solution:
    def canTransform(self, start: str, end: str) -> bool:
        if len(start)!=len(end): return False
        a=[(c,i) for i,c in enumerate(start) if c!="X"]
        b=[(c,i) for i,c in enumerate(end) if c!="X"]
        if len(a)!=len(b): return False
        for (c,i),(d,j) in zip(a,b):
            if c!=d: return False
            if c=="L" and j>i: return False
            if c=="R" and j<i: return False
        return True
if __name__=="__main__":
    s=Solution()
    assert s.canTransform("RXXLRXRXL","XRLXXRRLX") is True
    assert s.canTransform("X","L") is False
    print("OK")
