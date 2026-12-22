"""
Length of the final word in a string that may have trailing spaces.
Approach: walk from the end, skip spaces, then count letters.
Time O(n), Space O(1).
"""
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        i=len(s)-1
        while i>=0 and s[i]==" ": i-=1
        n=0
        while i>=0 and s[i]!=" ":
            n+=1; i-=1
        return n
if __name__ == "__main__":
    s=Solution()
    assert s.lengthOfLastWord("Hello World")==5
    assert s.lengthOfLastWord("   fly me   to   the moon  ")==4
    assert s.lengthOfLastWord("luffy is still joyboy")==6
    print("OK")
