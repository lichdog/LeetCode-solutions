"""
Rebuild a queue from (height, number of taller-or-equal people ahead) pairs.
Approach: place tallest people first (ties by smaller count first); each new
person inserts at index equal to their count, since everyone already placed
is at least as tall.
Time: O(n^2). Space: O(n).
"""
from typing import List


class Solution:
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        people.sort(key=lambda p: (-p[0], p[1]))
        queue = []
        for person in people:
            queue.insert(person[1], person)
        return queue


if __name__ == "__main__":
    sol = Solution()
    assert sol.reconstructQueue(
        [[7, 0], [4, 4], [7, 1], [5, 0], [6, 1], [5, 2]]) == [
        [5, 0], [7, 0], [5, 2], [6, 1], [4, 4], [7, 1]]
    assert sol.reconstructQueue(
        [[6, 0], [5, 0], [4, 0], [3, 2], [2, 2], [1, 4]]) == [
        [4, 0], [5, 0], [2, 2], [3, 2], [1, 4], [6, 0]]
    print("OK")
