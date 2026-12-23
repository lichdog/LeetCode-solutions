"""
Minimum rabbits given each answer says how many others share its colour.
Approach: group equal answers; round up to whole colour groups.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List
class Solution:
    def numRabbits(self, answers: List[int]) -> int:
        total=0
        for x,c in Counter(answers).items():
            size=x+1
            total+=((c+size-1)//size)*size
        return total
if __name__=="__main__":
    s=Solution()
    assert s.numRabbits([1,1,2])==5
    assert s.numRabbits([10,10,10])==11
    assert s.numRabbits([0,0,1,1,1])==6
    print("OK")
