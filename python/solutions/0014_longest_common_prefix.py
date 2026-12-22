"""
Longest prefix shared by every string in the list.
Approach: shrink the first string until every other string starts with it.
Time O(total chars), Space O(1).
"""
from typing import List
class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs: return ""
        pref=strs[0]
        for w in strs[1:]:
            while not w.startswith(pref):
                pref=pref[:-1]
                if not pref: return ""
        return pref
if __name__ == "__main__":
    s=Solution()
    assert s.longestCommonPrefix(["flower","flow","flight"])=="fl"
    assert s.longestCommonPrefix(["dog","racecar","car"])==""
    print("OK")
