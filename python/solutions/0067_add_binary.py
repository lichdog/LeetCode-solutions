"""
Summary: Add two binary strings and return the sum as a binary string.
Approach: Walk both strings from the right, adding bits plus a carry and
emitting result bits in reverse.
Complexity: O(max(n, m)) time and space.
"""

class Solution:
    def addBinary(self, a: str, b: str) -> str:
        i, j, carry = len(a) - 1, len(b) - 1, 0
        out = []
        while i >= 0 or j >= 0 or carry:
            total = carry
            if i >= 0:
                total += ord(a[i]) - 48
                i -= 1
            if j >= 0:
                total += ord(b[j]) - 48
                j -= 1
            out.append(str(total & 1))
            carry = total >> 1
        return "".join(reversed(out))

if __name__ == "__main__":
    s = Solution()
    assert s.addBinary("11", "1") == "100"
    assert s.addBinary("1010", "1011") == "10101"
    print("OK")
