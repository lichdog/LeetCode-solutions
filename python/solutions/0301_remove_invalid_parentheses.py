"""
Remove the fewest parentheses so the string becomes valid, listing every distinct result.
Approach: count the minimum left/right removals needed, then DFS choosing which to drop, pruning duplicates and negative balance.
Time: O(2^n) worst case. Space: O(n).
"""
from typing import List


class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
        remove_left = remove_right = 0
        for ch in s:
            if ch == "(":
                remove_left += 1
            elif ch == ")":
                if remove_left:
                    remove_left -= 1
                else:
                    remove_right += 1
        results = []

        def dfs(i, balance, left, right, path):
            if i == len(s):
                if balance == 0 and left == 0 and right == 0:
                    results.append("".join(path))
                return
            ch = s[i]
            if ch == "(" and left > 0:
                dfs(i + 1, balance, left - 1, right, path)
            if ch == ")" and right > 0:
                dfs(i + 1, balance, left, right - 1, path)
            if ch == "(":
                path.append(ch)
                dfs(i + 1, balance + 1, left, right, path)
                path.pop()
            elif ch == ")":
                if balance > 0:
                    path.append(ch)
                    dfs(i + 1, balance - 1, left, right, path)
                    path.pop()
            else:
                path.append(ch)
                dfs(i + 1, balance, left, right, path)
                path.pop()

        dfs(0, 0, remove_left, remove_right, [])
        return list(dict.fromkeys(results))


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.removeInvalidParentheses("()())()")) == ["(())()", "()()()"]
    assert sorted(sol.removeInvalidParentheses("(a)())()")) == ["(a())()", "(a)()()"]
    assert sol.removeInvalidParentheses(")(") == [""]
    print("OK")
