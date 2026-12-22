"""
Convert a Roman numeral string to its integer value.
Approach: scan left to right; a symbol before a larger one subtracts.
Time O(n), Space O(1).
"""
class Solution:
    def romanToInt(self, s: str) -> int:
        val={"I":1,"V":5,"X":10,"L":50,"C":100,"D":500,"M":1000}
        total=0
        for i,ch in enumerate(s):
            v=val[ch]
            if i+1<len(s) and v<val[s[i+1]]: total-=v
            else: total+=v
        return total
if __name__ == "__main__":
    s=Solution()
    assert s.romanToInt("III")==3
    assert s.romanToInt("LVIII")==58
    assert s.romanToInt("MCMXCIV")==1994
    print("OK")
