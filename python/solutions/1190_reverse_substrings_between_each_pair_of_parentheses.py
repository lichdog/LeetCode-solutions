"""
Reverse the characters inside each pair of parentheses, innermost first,
and remove the parentheses.
Approach: stack of character lists; '(' starts a new list, ')' pops a
list, reverses it, and appends it to the enclosing list.
Time: O(n^2) worst case. Space: O(n).
"""


class Solution:
    def reverseParentheses(self, s: str) -> str:
        stack = [[]]
        for ch in s:
            if ch == "(":
                stack.append([])
            elif ch == ")":
                inner = stack.pop()[::-1]
                stack[-1].extend(inner)
            else:
                stack[-1].append(ch)
        return "".join(stack[0])


if __name__ == "__main__":
    sol = Solution()
    assert sol.reverseParentheses("(abcd)") == "dcba"
    assert sol.reverseParentheses("(u(love)i)") == "iloveu"
    assert sol.reverseParentheses("(ed(et(oc))el)") == "leetcode"
    print("OK")
