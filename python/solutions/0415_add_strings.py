"""
Add two non-negative integers given as decimal strings.
Approach: grade-school addition from the least significant digit with carry.
Time: O(max(m, n)). Space: O(max(m, n)) for the output.
"""


class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j, carry = len(num1) - 1, len(num2) - 1, 0
        out = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(num1[i]) - ord("0")
                i -= 1
            if j >= 0:
                total += ord(num2[j]) - ord("0")
                j -= 1
            out.append(str(total % 10))
            carry = total // 10
        return "".join(reversed(out))


if __name__ == "__main__":
    sol = Solution()
    assert sol.addStrings("11", "123") == "134"
    assert sol.addStrings("456", "77") == "533"
    assert sol.addStrings("0", "0") == "0"
    print("OK")
