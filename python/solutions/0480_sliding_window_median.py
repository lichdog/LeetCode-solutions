"""
Median of every length-k sliding window.
Approach: maintain the window as a sorted list with binary-search insert and
delete, reading the middle element(s) each step.
Time: O(n * k). Space: O(k).
"""
from bisect import bisect_left, insort
from typing import List


class Solution:
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        window = sorted(nums[:k])
        out = []
        for i in range(k, len(nums) + 1):
            mid = k // 2
            if k % 2:
                out.append(float(window[mid]))
            else:
                out.append((window[mid - 1] + window[mid]) / 2)
            if i == len(nums):
                break
            del window[bisect_left(window, nums[i - k])]
            insort(window, nums[i])
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.medianSlidingWindow([1, 3, -1, -3, 5, 3, 6, 7], 3) == [
        1.0, -1.0, -1.0, 3.0, 5.0, 6.0]
    assert sol.medianSlidingWindow([1, 2, 3, 4, 2, 3, 1, 4, 2], 3) == [
        2.0, 3.0, 3.0, 3.0, 2.0, 3.0, 2.0]
    print("OK")
