"""
Sum of the minimum of every subarray, modulo 1e9+7.
Approach: monotonic stack finds for each element the span where it is
the designated minimum (strict on one side to avoid double counting).
Time: O(n). Space: O(n).
"""
from typing import List


class Solution:
    def sumSubarrayMins(self, arr: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(arr)
        left = [0]*n; right = [0]*n; stack = []
        for i, x in enumerate(arr):
            while stack and arr[stack[-1]] > x:
                stack.pop()
            left[i] = i - (stack[-1] if stack else -1)
            stack.append(i)
        stack.clear()
        for i in range(n-1, -1, -1):
            while stack and arr[stack[-1]] >= arr[i]:
                stack.pop()
            right[i] = (stack[-1] if stack else n) - i
            stack.append(i)
        return sum(x*l*r for x, l, r in zip(arr, left, right)) % MOD


if __name__ == "__main__":
    s = Solution()
    assert s.sumSubarrayMins([3,1,2,4]) == 17
    assert s.sumSubarrayMins([11,81,94,43,3]) == 444
    print("OK")
