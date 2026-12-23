"""
Substrings with equal consecutive 0s and 1s grouped together.
Approach: run lengths; add min of adjacent runs.
Time: O(n). Space: O(1).
"""
class Solution:
    def countBinarySubstrings(self, s: str) -> int:
        prev=cur=ans=0
        for i,c in enumerate(s):
            if i and c!=s[i-1]: ans+=min(prev,cur); prev,cur=cur,1
            else: cur+=1
        return ans+min(prev,cur)
if __name__=="__main__":
    s=Solution()
    assert s.countBinarySubstrings("00110011")==6
    assert s.countBinarySubstrings("10101")==4
    print("OK")
