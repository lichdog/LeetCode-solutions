"""
Generate the nth count-and-say term by repeatedly describing runs of digits.
Approach: start from "1" and rebuild each term by run-length encoding the previous one.
Time: O(n * L) for term length L. Space: O(L).
"""


class Solution:
    def countAndSay(self, n: int) -> str:
        term = "1"
        for _ in range(n - 1):
            parts = []
            i = 0
            while i < len(term):
                j = i
                while j < len(term) and term[j] == term[i]:
                    j += 1
                parts.append(str(j - i) + term[i])
                i = j
            term = "".join(parts)
        return term


if __name__ == "__main__":
    sol = Solution()
    assert sol.countAndSay(4) == "1211"
    assert sol.countAndSay(1) == "1"
    print("OK")
