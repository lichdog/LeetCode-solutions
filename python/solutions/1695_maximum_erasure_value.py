"""
Find the largest sum of a contiguous subarray whose elements are all
distinct.
Approach: sliding window with a set of values currently inside; when a
duplicate enters, shrink from the left until it is gone, tracking the
window sum throughout.
Time: O(n). Space: O(n).
"""


class Solution:
    def maximumUniqueSubarray(self, nums: list[int]) -> int:
        seen = set()
        left = window_sum = best = 0
        for x in nums:
            while x in seen:
                seen.remove(nums[left])
                window_sum -= nums[left]
                left += 1
            seen.add(x)
            window_sum += x
            best = max(best, window_sum)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.maximumUniqueSubarray([4, 2, 4, 5, 6]) == 17
    assert sol.maximumUniqueSubarray([5, 2, 1, 2, 5, 2, 1, 2, 5]) == 8
    print("OK")
