"""
Boxes contain candies, keys to other boxes, and more boxes; a box can
be opened if it is unlocked or you hold its key. Starting from the
initial boxes, maximise candies collected.
Approach: worklist of boxes in hand; open any that are unlocked or
whose key has been found, collecting candies, keys and contained boxes,
rechecking held boxes whenever a new key arrives.
Time: O(n + total contents). Space: O(n).
"""
from collections import deque
from typing import List


class Solution:
    def maxCandies(self, status: List[int], candies: List[int],
                   keys: List[List[int]], containedBoxes: List[List[int]],
                   initialBoxes: List[int]) -> int:
        have_key = [False] * len(status)
        held = deque(initialBoxes)
        in_hand = set(initialBoxes)
        opened = set()
        total = 0
        progress = True
        while progress:
            progress = False
            for _ in range(len(held)):
                box = held.popleft()
                if box in opened:
                    continue
                if status[box] or have_key[box]:
                    opened.add(box)
                    in_hand.discard(box)
                    total += candies[box]
                    progress = True
                    for key in keys[box]:
                        have_key[key] = True
                    for inner in containedBoxes[box]:
                        if inner not in opened and inner not in in_hand:
                            held.append(inner)
                            in_hand.add(inner)
                else:
                    held.append(box)
        return total


if __name__ == "__main__":
    sol = Solution()
    assert sol.maxCandies(
        [1, 0, 1, 0], [7, 5, 4, 100],
        [[], [], [1], []], [[1, 2], [3], [], []], [0]) == 16
    assert sol.maxCandies(
        [1, 0, 0, 0, 0, 0], [1, 1, 1, 1, 1, 1],
        [[1, 2, 3, 4, 5], [], [], [], [], []],
        [[1, 2, 3, 4, 5], [], [], [], [], []], [0]) == 6
    assert sol.maxCandies(
        [1, 1, 1], [100, 1, 100],
        [[], [0, 2], []], [[1], [], []], [1]) == 1
    print("OK")
