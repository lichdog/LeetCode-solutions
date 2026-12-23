"""
For each position, distance to the nearest occurrence of a character.
Approach: sweep both directions remembering the last seen index.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def shortestToChar(self, s: str, c: str) -> List[int]:
        n = len(s); ans = [n]*n; prev = -n
        for i, ch in enumerate(s):
            if ch == c:
                prev = i
            ans[i] = i - prev
        prev = 2*n
        for i in range(n-1, -1, -1):
            if s[i] == c:
                prev = i
            ans[i] = min(ans[i], prev - i)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.shortestToChar("loveleetcode", "e") == \
        [3,2,1,0,1,0,0,1,2,2,1,0]
    assert s.shortestToChar("aaab", "b") == [3,2,1,0]
    print("OK")
