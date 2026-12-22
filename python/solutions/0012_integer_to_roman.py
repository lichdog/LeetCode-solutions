"""
Convert an integer (1..3999) to a Roman numeral.
Approach: greedy table including subtractive pairs, largest first.
Time O(1) (bounded output), Space O(1).
"""
class Solution:
    def intToRoman(self, num: int) -> str:
        table=[(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),(100,"C"),(90,"XC"),
               (50,"L"),(40,"XL"),(10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]
        out=[]
        for v,sym in table:
            while num>=v:
                out.append(sym); num-=v
        return "".join(out)
if __name__ == "__main__":
    s=Solution()
    assert s.intToRoman(3749)=="MMMDCCXLIX"
    assert s.intToRoman(58)=="LVIII"
    assert s.intToRoman(1994)=="MCMXCIV"
    print("OK")
