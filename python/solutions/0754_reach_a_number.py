"""
Minimum moves 1,2,3,... with chosen signs to reach target.
Approach: accumulate until sum >= |target| with matching parity.
Time: O(sqrt(target)). Space: O(1).
"""
class Solution:
    def reachNumber(self, target: int) -> int:
        target=abs(target); step=total=0
        while total<target or (total-target)%2:
            step+=1; total+=step
        return step
if __name__=="__main__":
    s=Solution()
    assert s.reachNumber(1)==1
    assert s.reachNumber(2)==3
    assert s.reachNumber(3)==2
    print("OK")
