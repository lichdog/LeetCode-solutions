"""
22. Generate Parentheses (Medium) - Backtracking
Summary: All well-formed strings of n pairs of parentheses.
Approach: Backtrack adding '(' while opens < n and ')' while
closes < opens, guaranteeing validity throughout.
Complexity: O(Catalan(n) * n) time, O(n) recursion space.
"""
from typing import List

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        out, path = [], []
        def bt(opened, closed):
            if opened == closed == n:
                out.append("".join(path))
                return
            if opened < n:
                path.append("(")
                bt(opened + 1, closed)
                path.pop()
            if closed < opened:
                path.append(")")
                bt(opened, closed + 1)
                path.pop()
        bt(0, 0)
        return out

if __name__ == "__main__":
    s = Solution()
    assert s.generateParenthesis(3) == ["((()))","(()())","(())()","()(())","()()()"]
    assert s.generateParenthesis(1) == ["()"]
    print("OK")
