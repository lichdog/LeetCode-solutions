"""
Give each child at least one candy; a higher-rated neighbour must get more.
Approach: left pass enforces rises, right pass enforces falls, taking max.
Time O(n), Space O(n).
"""
from typing import List
class Solution:
    def candy(self, ratings: List[int]) -> int:
        n=len(ratings); give=[1]*n
        for i in range(1,n):
            if ratings[i]>ratings[i-1]: give[i]=give[i-1]+1
        for i in range(n-2,-1,-1):
            if ratings[i]>ratings[i+1]: give[i]=max(give[i],give[i+1]+1)
        return sum(give)
if __name__ == "__main__":
    s=Solution()
    assert s.candy([1,0,2])==5
    assert s.candy([1,2,2])==4
    print("OK")
