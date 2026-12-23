"""
Fewest clips covering [0, time], or -1 if impossible.
Approach: greedy jump game over furthest reach from each start point.
Time: O(n + time). Space: O(time).
"""
from typing import List


class Solution:
    def videoStitching(self, clips: List[List[int]], time: int) -> int:
        reach = [0] * (time + 1)
        for start, end in clips:
            if start <= time:
                reach[start] = max(reach[start], end)
        count = cur_end = next_end = 0
        for t in range(time):
            next_end = max(next_end, reach[t])
            if t == cur_end:
                if next_end <= t:
                    return -1
                count += 1
                cur_end = next_end
                if cur_end >= time:
                    return count
        return count


if __name__ == "__main__":
    sol = Solution()
    assert sol.videoStitching([[0, 2], [4, 6], [8, 10], [1, 9], [1, 5], [5, 9]], 10) == 3
    assert sol.videoStitching([[0, 1], [1, 2]], 5) == -1
    assert sol.videoStitching([[0, 1], [6, 8], [0, 2], [5, 6], [0, 4], [0, 3], [6, 7], [1, 3], [4, 7], [1, 4], [2, 5], [2, 6], [3, 4], [4, 5], [5, 7], [6, 9]], 9) == 3
    print("OK")
