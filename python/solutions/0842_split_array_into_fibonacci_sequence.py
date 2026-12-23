"""
Split a digit string into a Fibonacci-like sequence of at least three
numbers, each at most 2^31 - 1, with no leading zeros.
Approach: choose the first two numbers by their lengths, then greedily
match each required sum against the remaining digits.
Time: O(n^3). Space: O(n).
"""
from typing import List


class Solution:
    def splitIntoFibonacci(self, num: str) -> List[int]:
        n = len(num); limit = 2**31 - 1

        def ok(t):
            return t == "0" or not t.startswith("0")
        for i in range(1, n):
            for j in range(i+1, n):
                a, b = num[:i], num[i:j]
                if not ok(a) or not ok(b):
                    continue
                x, y = int(a), int(b)
                if x > limit or y > limit:
                    continue
                seq = [x, y]; pos = j
                while pos < n:
                    nxt = str(seq[-1] + seq[-2])
                    if int(nxt) > limit or not num.startswith(nxt, pos):
                        break
                    seq.append(int(nxt)); pos += len(nxt)
                if pos == n and len(seq) >= 3:
                    return seq
        return []


if __name__ == "__main__":
    s = Solution()
    assert s.splitIntoFibonacci("123456579") == [123, 456, 579]
    assert s.splitIntoFibonacci("112358130") == []
    assert s.splitIntoFibonacci("0123") == []
    print("OK")
