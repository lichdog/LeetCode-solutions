"""
Longest subarray containing at most two distinct values.
Approach: sliding window with a frequency map, shrinking when a third
type appears.
Time: O(n). Space: O(1).
"""
from typing import List
from collections import Counter


class Solution:
    def totalFruit(self, fruits: List[int]) -> int:
        cnt = Counter(); left = ans = 0
        for right, x in enumerate(fruits):
            cnt[x] += 1
            while len(cnt) > 2:
                y = fruits[left]; cnt[y] -= 1
                if cnt[y] == 0:
                    del cnt[y]
                left += 1
            ans = max(ans, right - left + 1)
        return ans


if __name__ == "__main__":
    s = Solution()
    assert s.totalFruit([1,2,1]) == 3
    assert s.totalFruit([0,1,2,2]) == 3
    assert s.totalFruit([1,2,3,2,2]) == 4
    print("OK")
