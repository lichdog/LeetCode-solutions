"""
Smallest number obtainable by deleting exactly k digits.
Approach: monotonic increasing stack - drop a larger previous digit whenever
deletions remain; trim leftovers from the end and strip leading zeros.
Time: O(n). Space: O(n).
"""


class Solution:
    def removeKdigits(self, num: str, k: int) -> str:
        stack = []
        for ch in num:
            while k and stack and stack[-1] > ch:
                stack.pop()
                k -= 1
            stack.append(ch)
        if k:
            stack = stack[:-k]
        return "".join(stack).lstrip("0") or "0"


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeKdigits("1432219", 3) == "1219"
    assert sol.removeKdigits("10200", 1) == "200"
    assert sol.removeKdigits("10", 2) == "0"
    print("OK")
