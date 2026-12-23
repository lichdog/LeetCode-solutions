"""
Minimum ASCII sum deleted to make two strings equal.
Approach: DP over prefixes; delete from either or match equal chars free.
Time: O(mn). Space: O(n).
"""
class Solution:
    def minimumDeleteSum(self, s1: str, s2: str) -> int:
        dp=[0]*(len(s2)+1)
        for j,c in enumerate(s2,1): dp[j]=dp[j-1]+ord(c)
        for c1 in s1:
            prev=dp[0]; dp[0]+=ord(c1)
            for j,c2 in enumerate(s2,1):
                cur=dp[j]
                dp[j]=prev if c1==c2 else min(dp[j]+ord(c1),dp[j-1]+ord(c2))
                prev=cur
        return dp[-1]
if __name__=="__main__":
    s=Solution()
    assert s.minimumDeleteSum("sea","eat")==231
    assert s.minimumDeleteSum("delete","leet")==403
    print("OK")
