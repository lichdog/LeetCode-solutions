"""
Split string so each letter appears in only one part; return part sizes.
Approach: last occurrence per letter, cut when scan reaches furthest last.
Time: O(n). Space: O(1).
"""
from typing import List
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last={c:i for i,c in enumerate(s)}; ans=[]; start=end=0
        for i,c in enumerate(s):
            end=max(end,last[c])
            if i==end: ans.append(end-start+1); start=i+1
        return ans
if __name__=="__main__":
    s=Solution()
    assert s.partitionLabels("ababcbacadefegdehijhklij")==[9,7,8]
    assert s.partitionLabels("eccbbbbdec")==[10]
    print("OK")
