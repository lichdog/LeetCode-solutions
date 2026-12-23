"""
Intervals of at least three identical consecutive characters.
Approach: scan runs of equal characters, record long ones.
Time: O(n). Space: O(1) besides output.
"""
from typing import List


class Solution:
    def largeGroupPositions(self, s: str) -> List[List[int]]:
        ans, i, n = [], 0, len(s)
        while i < n:
            j = i
            while j < n and s[j] == s[i]:
                j += 1
            if j - i >= 3:
                ans.append([i, j-1])
            i = j
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.largeGroupPositions("abbxxxxzzy") == [[3,6]]
    assert s.largeGroupPositions("abc") == []
    assert s.largeGroupPositions("abcdddeeeeaabbbcd") == [[3,5],[6,9],[12,14]]
    print("OK")
