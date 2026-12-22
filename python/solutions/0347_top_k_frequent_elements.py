"""
The k values that occur most often in the array.
Approach: count frequencies, then bucket values by frequency and collect from the highest bucket down.
Time: O(n). Space: O(n).
"""
from collections import Counter
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = Counter(nums)
        buckets = [[] for _ in range(len(nums) + 1)]
        for value, freq in counts.items():
            buckets[freq].append(value)
        ans = []
        for freq in range(len(nums), 0, -1):
            ans.extend(buckets[freq])
            if len(ans) >= k:
                return ans[:k]
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sol.topKFrequent([1], 1) == [1]
    print("OK")
