"""
Each item is discounted by the price of the first later item costing no
more than it (if any).
Approach: monotonic increasing stack scanned from the right.
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def finalPrices(self, prices: List[int]) -> List[int]:
        out = prices[:]
        stack = []
        for i in range(len(prices) - 1, -1, -1):
            while stack and stack[-1] > prices[i]:
                stack.pop()
            if stack:
                out[i] -= stack[-1]
            stack.append(prices[i])
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.finalPrices([8, 4, 6, 2, 3]) == [4, 2, 4, 2, 3]
    assert s.finalPrices([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert s.finalPrices([10, 1, 1, 6]) == [9, 0, 1, 6]
    print("OK")
