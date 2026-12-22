"""
Smallest lexicographic subsequence containing each distinct letter exactly once.
Approach: monotonic stack; pop a larger letter only if it occurs again later, and skip letters already kept.
Time: O(n). Space: O(1) alphabet-sized.
"""
from collections import Counter


class Solution:
    def removeDuplicateLetters(self, s: str) -> str:
        remaining = Counter(s)
        kept = set()
        stack = []
        for ch in s:
            remaining[ch] -= 1
            if ch in kept:
                continue
            while stack and stack[-1] > ch and remaining[stack[-1]] > 0:
                kept.discard(stack.pop())
            stack.append(ch)
            kept.add(ch)
        return "".join(stack)


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeDuplicateLetters("bcabc") == "abc"
    assert sol.removeDuplicateLetters("cbacdcbc") == "acdb"
    print("OK")
