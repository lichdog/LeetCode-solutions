"""
Summary: Multiply two complex numbers given as a+bi strings.
Approach: Parse real and imaginary parts and apply (a+bi)(c+di) =
(ac-bd) + (ad+bc)i.
Time: O(n). Space: O(n).
"""


class Solution:
    def complexNumberMultiply(self, num1: str, num2: str) -> str:
        def parse(s):
            real, imag = s[:-1].split("+")
            return int(real), int(imag)

        a, b = parse(num1)
        c, d = parse(num2)
        return f"{a * c - b * d}+{a * d + b * c}i"


if __name__ == "__main__":
    s = Solution()
    assert s.complexNumberMultiply("1+1i", "1+1i") == "0+2i"
    assert s.complexNumberMultiply("1+-1i", "1+-1i") == "0+-2i"
    print("OK")
