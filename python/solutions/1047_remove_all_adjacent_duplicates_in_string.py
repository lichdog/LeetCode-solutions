"""
Repeatedly delete pairs of equal adjacent letters until none remain.
Approach: stack; pop when the top equals the incoming letter.
Time: O(n). Space: O(n).
"""


class Solution:
    def removeDuplicates(self, s: str) -> str:
        stack = []
        for ch in s:
            if stack and stack[-1] == ch:
                stack.pop()
            else:
                stack.append(ch)
        return ''.join(stack)


if __name__ == "__main__":
    sol = Solution()
    assert sol.removeDuplicates("abbaca") == "ca"
    assert sol.removeDuplicates("azxxzy") == "ay"
    print("OK")
