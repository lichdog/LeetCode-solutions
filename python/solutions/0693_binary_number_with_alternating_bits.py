"""
Whether binary representation has no equal adjacent bits.
Approach: n ^ (n>>1) should be all ones.
Time: O(1). Space: O(1).
"""
class Solution:
    def hasAlternatingBits(self, n: int) -> bool:
        x=n^(n>>1)
        return x&(x+1)==0
if __name__=="__main__":
    s=Solution()
    assert s.hasAlternatingBits(5) is True
    assert s.hasAlternatingBits(3) is False
    print("OK")
