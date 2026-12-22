"""
Is the string a palindrome ignoring case and non-alphanumeric characters?
Approach: two pointers skipping junk, comparing lowercased characters.
Time O(n), Space O(1).
"""
class Solution:
    def isPalindrome(self, s: str) -> bool:
        lo,hi=0,len(s)-1
        while lo<hi:
            while lo<hi and not s[lo].isalnum(): lo+=1
            while lo<hi and not s[hi].isalnum(): hi-=1
            if s[lo].lower()!=s[hi].lower(): return False
            lo+=1; hi-=1
        return True
if __name__ == "__main__":
    s=Solution()
    assert s.isPalindrome("A man, a plan, a canal: Panama") is True
    assert s.isPalindrome("race a car") is False
    assert s.isPalindrome(" ") is True
    print("OK")
