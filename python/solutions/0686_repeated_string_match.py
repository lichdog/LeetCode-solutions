"""
Minimum repetitions of a so that b is a substring, or -1.
Approach: repeat enough to cover b plus one extra copy, then search.
Time: O(|a|+|b|). Space: O(|a|+|b|).
"""
class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        reps=(len(b)+len(a)-1)//len(a)
        s=a*reps
        if b in s: return reps
        if b in s+a: return reps+1
        return -1

if __name__=="__main__":
    s=Solution()
    assert s.repeatedStringMatch("abcd","cdabcdab")==3
    assert s.repeatedStringMatch("a","aa")==2
    print("OK")
