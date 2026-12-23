"""
Evaluate a boolean expression built from t, f, !(...), &(...,...) and
|(...,...).
Approach: recursive descent with an index pointer; parse one expression,
dispatching on the operator and collecting comma-separated subresults.
Time: O(n). Space: O(n) recursion.
"""


class Solution:
    def parseBoolExpr(self, expression: str) -> bool:
        self.s = expression
        self.i = 0
        return self._parse()

    def _parse(self) -> bool:
        ch = self.s[self.i]
        self.i += 1
        if ch == "t":
            return True
        if ch == "f":
            return False
        self.i += 1  # '('
        vals = [self._parse()]
        while self.s[self.i] == ",":
            self.i += 1
            vals.append(self._parse())
        self.i += 1  # ')'
        if ch == "!":
            return not vals[0]
        if ch == "&":
            return all(vals)
        return any(vals)


if __name__ == "__main__":
    sol = Solution()
    assert sol.parseBoolExpr("&(|(f))") is False
    assert sol.parseBoolExpr("|(f,f,f,t)") is True
    assert sol.parseBoolExpr("!(&(f,t))") is True
    print("OK")
