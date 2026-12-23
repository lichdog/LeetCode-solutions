"""
Score a record of numbers, C (cancel), D (double), + (sum last two).
Approach: stack of valid scores.
Time: O(n). Space: O(n).
"""
from typing import List

class Solution:
    def calPoints(self, operations: List[str]) -> int:
        st=[]
        for op in operations:
            if op=="C": st.pop()
            elif op=="D": st.append(2*st[-1])
            elif op=="+": st.append(st[-1]+st[-2])
            else: st.append(int(op))
        return sum(st)

if __name__=="__main__":
    s=Solution()
    assert s.calPoints(["5","2","C","D","+"])==30
    assert s.calPoints(["5","-2","4","C","D","9","+","+"])==27
    assert s.calPoints(["1","C"])==0
    print("OK")
