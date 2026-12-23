"""
Numbers in range divisible by each of their non-zero digits (no zero digits).
Approach: test each candidate digit by digit.
Time: O(range * digits). Space: O(range).
"""
from typing import List
class Solution:
    def selfDividingNumbers(self, left: int, right: int) -> List[int]:
        ans=[]
        for n in range(left,right+1):
            x=n; ok=True
            while x:
                d=x%10
                if d==0 or n%d: ok=False; break
                x//=10
            if ok: ans.append(n)
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.selfDividingNumbers(1,22)==[1,2,3,4,5,6,7,8,9,11,12,15,22]
    assert s.selfDividingNumbers(47,85)==[48,55,66,77]
    print("OK")
