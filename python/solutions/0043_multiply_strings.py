"""
Multiply two non-negative integers given as decimal strings.
Approach: grade-school multiplication into a digit array, then propagate carries.
Time: O(m*n). Space: O(m+n).
"""


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        digits = [0] * (len(num1) + len(num2))
        for i in range(len(num1) - 1, -1, -1):
            for j in range(len(num2) - 1, -1, -1):
                digits[i + j + 1] += int(num1[i]) * int(num2[j])
        for k in range(len(digits) - 1, 0, -1):
            digits[k - 1] += digits[k] // 10
            digits[k] %= 10
        start = 0 if digits[0] else 1
        return "".join(str(d) for d in digits[start:])


if __name__ == "__main__":
    sol = Solution()
    assert sol.multiply("2", "3") == "6"
    assert sol.multiply("123", "456") == "56088"
    print("OK")
