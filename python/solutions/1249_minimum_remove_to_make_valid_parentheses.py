"""
Remove the minimum number of parentheses so the remaining string is
valid (balanced), keeping all other characters.
Approach: stack the indices of unmatched '('; a ')' with an empty stack
is removed, and any '(' left on the stack at the end is removed.
Time: O(n). Space: O(n).
"""


class Solution:
    def minRemoveToMakeValid(self, s: str) -> str:
        remove = set()
        stack = []
        for i, ch in enumerate(s):
            if ch == "(":
                stack.append(i)
            elif ch == ")":
                if stack:
                    stack.pop()
                else:
                    remove.add(i)
        remove.update(stack)
        return "".join(ch for i, ch in enumerate(s) if i not in remove)


if __name__ == "__main__":
    sol = Solution()
    assert sol.minRemoveToMakeValid("lee(t(c)o)de)") == "lee(t(c)o)de"
    assert sol.minRemoveToMakeValid("a)b(c)d") == "ab(c)d"
    assert sol.minRemoveToMakeValid("))((") == ""
    print("OK")
