"""
Summary: Tasks take one interval each; identical tasks need n intervals of
cooling between them. Minimum total intervals including idle time.
Approach: The most frequent task dictates frames: (maxfreq-1) full frames of
width n+1 plus the number of tasks sharing that frequency, but never less
than the task count.
Time: O(len(tasks)). Space: O(1) for 26 letters.
"""
from collections import Counter
from typing import List


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        maxfreq = max(counts.values())
        num_max = sum(1 for c in counts.values() if c == maxfreq)
        return max(len(tasks), (maxfreq - 1) * (n + 1) + num_max)


if __name__ == "__main__":
    s = Solution()
    assert s.leastInterval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert s.leastInterval(["A", "C", "A", "B", "D", "B"], 1) == 6
    assert s.leastInterval(["A", "A", "A", "B", "B", "B"], 3) == 10
    print("OK")
