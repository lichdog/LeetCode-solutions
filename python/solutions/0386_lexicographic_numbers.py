"""
The numbers 1..n in dictionary (lexicographic) order.
Approach: walk the implicit decimal trie depth-first: multiply by 10 to go
deeper, otherwise step to the next sibling, backing out past trailing 9s.
Time: O(n). Space: O(1) besides the output.
"""
from typing import List


class Solution:
    def lexicalOrder(self, n: int) -> List[int]:
        out = []
        cur = 1
        for _ in range(n):
            out.append(cur)
            if cur * 10 <= n:
                cur *= 10
            else:
                while cur % 10 == 9 or cur + 1 > n:
                    cur //= 10
                cur += 1
        return out


if __name__ == "__main__":
    sol = Solution()
    assert sol.lexicalOrder(13) == [1, 10, 11, 12, 13, 2, 3, 4, 5, 6, 7, 8, 9]
    assert sol.lexicalOrder(2) == [1, 2]
    print("OK")
