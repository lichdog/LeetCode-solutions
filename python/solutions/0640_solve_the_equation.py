"""
Summary: Solve a linear equation in x with integer coefficients, reporting
x=value, no solution, or infinite solutions.
Approach: Parse each side into coefficient of x and constant, move terms
across, then divide.
Time: O(n). Space: O(n).
"""
import re


class Solution:
    def solveEquation(self, equation: str) -> str:
        def parse(side):
            coeff = const = 0
            for term in re.findall(r"[+-]?[^+-]+", side):
                if term.endswith("x"):
                    body = term[:-1]
                    coeff += 1 if body in ("", "+") else -1 if body == "-" else int(body)
                else:
                    const += int(term)
            return coeff, const

        left, right = equation.split("=")
        lc, lk = parse(left)
        rc, rk = parse(right)
        coeff, const = lc - rc, rk - lk
        if coeff == 0:
            return "Infinite solutions" if const == 0 else "No solution"
        return f"x={const // coeff}"


if __name__ == "__main__":
    s = Solution()
    assert s.solveEquation("x+5-3+x=6+x-2") == "x=2"
    assert s.solveEquation("x=x") == "Infinite solutions"
    assert s.solveEquation("2x=x") == "x=0"
    print("OK")
