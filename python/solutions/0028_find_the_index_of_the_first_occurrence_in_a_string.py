"""
First index where needle occurs in haystack, else -1.
Approach: Knuth-Morris-Pratt; precompute longest proper prefix-suffix
lengths so the haystack pointer never backs up.
Time O(n+m), Space O(m).
"""
class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if not needle: return 0
        lps=[0]*len(needle); length=0; i=1
        while i<len(needle):
            if needle[i]==needle[length]:
                length+=1; lps[i]=length; i+=1
            elif length:
                length=lps[length-1]
            else:
                i+=1
        j=0
        for i,ch in enumerate(haystack):
            while j and ch!=needle[j]: j=lps[j-1]
            if ch==needle[j]: j+=1
            if j==len(needle): return i-j+1
        return -1
if __name__ == "__main__":
    s=Solution()
    assert s.strStr("sadbutsad","sad")==0
    assert s.strStr("leetcode","leeto")==-1
    print("OK")
