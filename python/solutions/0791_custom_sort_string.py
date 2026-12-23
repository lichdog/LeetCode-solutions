"""
Permute s so characters follow order given by order string.
Approach: emit counts in order, then remaining characters.
Time: O(|s|+|order|). Space: O(|s|).
"""
from collections import Counter
class Solution:
    def customSortString(self, order: str, s: str) -> str:
        cnt=Counter(s); out=[]
        for c in order: out.append(c*cnt.pop(c,0))
        for c,n in cnt.items(): out.append(c*n)
        return "".join(out)
if __name__=="__main__":
    s=Solution()
    assert s.customSortString("cba","abcd")=="cbad"
    assert s.customSortString("bcafg","abcd")=="bcad"
    print("OK")
