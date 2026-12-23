"""
k-th symbol (1-indexed) in row n built by 0->01, 1->10.
Approach: parity of popcount of k-1.
Time: O(1). Space: O(1).
"""
class Solution:
    def kthGrammar(self, n: int, k: int) -> int:
        return bin(k-1).count("1")%2
if __name__=="__main__":
    s=Solution()
    assert s.kthGrammar(1,1)==0
    assert s.kthGrammar(2,1)==0
    assert s.kthGrammar(2,2)==1
    print("OK")
