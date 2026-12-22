"""
Can s be obtained from t by deleting characters, keeping order?
Approach: one pointer into s, advance it whenever t matches.
Time O(|t|), Space O(1).
"""
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        i=0
        for ch in t:
            if i<len(s) and s[i]==ch: i+=1
        return i==len(s)
if __name__ == "__main__":
    sol=Solution()
    assert sol.isSubsequence("abc","ahbgdc") is True
    assert sol.isSubsequence("axc","ahbgdc") is False
    print("OK")
