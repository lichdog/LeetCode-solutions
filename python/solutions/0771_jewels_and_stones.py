"""
Count stones that are jewel types.
Approach: set lookup per stone.
Time: O(|jewels|+|stones|). Space: O(|jewels|).
"""
class Solution:
    def numJewelsInStones(self, jewels: str, stones: str) -> int:
        j=set(jewels)
        return sum(c in j for c in stones)
if __name__=="__main__":
    s=Solution()
    assert s.numJewelsInStones("aA","aAAbbbb")==3
    assert s.numJewelsInStones("z","ZZ")==0
    print("OK")
