"""
Convert uppercase ASCII letters to lowercase.
Approach: shift A-Z by 32, leave others.
Time: O(n). Space: O(n).
"""
class Solution:
    def toLowerCase(self, s: str) -> str:
        return "".join(chr(ord(c)+32) if "A"<=c<="Z" else c for c in s)
if __name__=="__main__":
    s=Solution()
    assert s.toLowerCase("Hello")=="hello"
    assert s.toLowerCase("here")=="here"
    assert s.toLowerCase("LOVELY")=="lovely"
    print("OK")
