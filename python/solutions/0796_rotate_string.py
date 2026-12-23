"""
Whether goal is a rotation of s.
Approach: equal length and goal occurs in s+s.
Time: O(n). Space: O(n).
"""
class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        return len(s)==len(goal) and goal in s+s
if __name__=="__main__":
    s=Solution()
    assert s.rotateString("abcde","cdeab") is True
    assert s.rotateString("abcde","abced") is False
    print("OK")
