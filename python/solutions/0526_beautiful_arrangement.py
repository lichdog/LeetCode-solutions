"""
Summary: Count permutations of 1..n where at each 1-based position i, the
value divides i or is divided by i.
Approach: Backtracking placing values position by position, pruning any that
violate the divisibility condition.
Time: O(number of valid partial permutations). Space: O(n).
"""


class Solution:
    def countArrangement(self, n: int) -> int:
        used = [False] * (n + 1)

        def place(pos):
            if pos > n:
                return 1
            total = 0
            for v in range(1, n + 1):
                if not used[v] and (v % pos == 0 or pos % v == 0):
                    used[v] = True
                    total += place(pos + 1)
                    used[v] = False
            return total

        return place(1)


if __name__ == "__main__":
    s = Solution()
    assert s.countArrangement(2) == 2
    assert s.countArrangement(1) == 1
    print("OK")
