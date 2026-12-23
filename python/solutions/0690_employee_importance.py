"""
Total importance of an employee and all direct/indirect subordinates.
Approach: map id to employee, DFS the hierarchy.
Time: O(n). Space: O(n).
"""
from typing import List
class Employee:
    def __init__(self,id=0,importance=0,subordinates=None):
        self.id=id; self.importance=importance; self.subordinates=subordinates or []
class Solution:
    def getImportance(self, employees: List[Employee], id: int) -> int:
        by={e.id:e for e in employees}
        def dfs(i): return by[i].importance+sum(dfs(s) for s in by[i].subordinates)
        return dfs(id)
if __name__=="__main__":
    s=Solution()
    emps=[Employee(1,5,[2,3]),Employee(2,3,[]),Employee(3,3,[])]
    assert s.getImportance(emps,1)==11
    assert s.getImportance([Employee(1,2,[5]),Employee(5,-3,[])],5)==-3
    print("OK")
