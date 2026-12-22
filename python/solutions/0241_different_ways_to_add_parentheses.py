"""
Every value obtainable by parenthesizing an arithmetic expression
of numbers and +, - and * in all possible ways.
Approach: split at each operator and combine the memoized results
of the left and right sub-expressions.
Time: O(Catalan(n) * n) results. Space: O(Catalan(n) * n).
"""
from functools import lru_cache
from typing import List, Tuple


class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:
        @lru_cache(maxsize=None)
        def solve(expr: str) -> Tuple[int, ...]:
            results = []
            for i, ch in enumerate(expr):
                if ch in "+-*":
                    for left in solve(expr[:i]):
                        for right in solve(expr[i + 1:]):
                            if ch == "+":
                                results.append(left + right)
                            elif ch == "-":
                                results.append(left - right)
                            else:
                                results.append(left * right)
            if not results:
                results.append(int(expr))
            return tuple(results)

        return list(solve(expression))


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.diffWaysToCompute("2-1-1")) == [0, 2]
    assert sorted(sol.diffWaysToCompute("2*3-4*5")) == [-34, -14, -10, -10, 10]
    print("OK")
