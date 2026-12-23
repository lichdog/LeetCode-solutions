"""
Hand out candies in rounds, giving 1, then 2, then 3, ... to people in
turn (wrapping around), until the candies run out; return each total.
Approach: simulate the handouts directly, capping the last gift at what
remains.
Time: O(sqrt(candies)). Space: O(num_people).
"""
from typing import List


class Solution:
    def distributeCandies(self, candies: int, num_people: int) -> List[int]:
        ans = [0] * num_people
        give = 1
        i = 0
        while candies > 0:
            take = min(give, candies)
            ans[i] += take
            candies -= take
            give += 1
            i = (i + 1) % num_people
        return ans


if __name__ == "__main__":
    sol = Solution()
    assert sol.distributeCandies(7, 4) == [1, 2, 3, 1]
    assert sol.distributeCandies(10, 3) == [5, 2, 3]
    print("OK")
