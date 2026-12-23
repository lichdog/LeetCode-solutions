"""
Lexicographically smallest subsequence containing each distinct character exactly once.
Approach: monotonic stack, popping a larger letter only if it occurs again later.
Time: O(n). Space: O(n).
"""
from collections import Counter


class Solution:
    def smallestSubsequence(self, s: str) -> str:
        remaining = Counter(s)
        stack = []
        in_stack = set()
        for ch in s:
            remaining[ch] -= 1
            if ch in in_stack:
                continue
            while stack and stack[-1] > ch and remaining[stack[-1]]:
                in_stack.discard(stack.pop())
            stack.append(ch)
            in_stack.add(ch)
        return ''.join(stack)


if __name__ == "__main__":
    sol = Solution()
    assert sol.smallestSubsequence("bcabc") == "abc"
    assert sol.smallestSubsequence("cbacdcbc") == "acdb"
    print("OK")
