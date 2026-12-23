"""
Smallest letter greater than target, wrapping to first.
Approach: bisect_right, modulo length.
Time: O(log n). Space: O(1).
"""
import bisect
from typing import List
class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        return letters[bisect.bisect_right(letters,target)%len(letters)]
if __name__=="__main__":
    s=Solution()
    assert s.nextGreatestLetter(["c","f","j"],"a")=="c"
    assert s.nextGreatestLetter(["c","f","j"],"c")=="f"
    assert s.nextGreatestLetter(["c","f","j"],"z")=="c"
    print("OK")
