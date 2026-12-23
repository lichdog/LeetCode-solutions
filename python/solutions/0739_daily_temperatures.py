"""
Days to wait for a warmer temperature, else 0.
Approach: decreasing monotonic stack of indices.
Time: O(n). Space: O(n).
"""
from typing import List
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        ans=[0]*len(temperatures); st=[]
        for i,t in enumerate(temperatures):
            while st and temperatures[st[-1]]<t:
                j=st.pop(); ans[j]=i-j
            st.append(i)
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.dailyTemperatures([73,74,75,71,69,72,76,73])==[1,1,4,2,1,1,0,0]
    assert s.dailyTemperatures([30,40,50,60])==[1,1,1,0]
    assert s.dailyTemperatures([30,60,90])==[1,1,0]
    print("OK")
