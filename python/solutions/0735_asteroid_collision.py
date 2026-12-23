"""
Surviving asteroids; right-movers collide with left-movers, smaller explodes.
Approach: stack simulation.
Time: O(n). Space: O(n).
"""
from typing import List
class Solution:
    def asteroidCollision(self, asteroids: List[int]) -> List[int]:
        st=[]
        for a in asteroids:
            alive=True
            while alive and a<0 and st and st[-1]>0:
                if st[-1]<-a: st.pop(); continue
                if st[-1]==-a: st.pop()
                alive=False
            if alive: st.append(a)
        return st
if __name__=="__main__":
    s=Solution()
    assert s.asteroidCollision([5,10,-5])==[5,10]
    assert s.asteroidCollision([8,-8])==[]
    assert s.asteroidCollision([10,2,-5])==[10]
    print("OK")
