"""
Longest string using at most a/b/c copies of each letter with no three
identical letters in a row.
Approach: greedy with a max-heap; if the top letter would make a triple,
use the runner-up instead.
Time: O((a+b+c) log 3). Space: O(1).
"""
import heapq


class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        heap = [(-cnt, ch) for cnt, ch in ((a, "a"), (b, "b"), (c, "c")) if cnt]
        heapq.heapify(heap)
        out = []
        while heap:
            cnt, ch = heapq.heappop(heap)
            if len(out) >= 2 and out[-1] == out[-2] == ch:
                if not heap:
                    break
                cnt2, ch2 = heapq.heappop(heap)
                out.append(ch2)
                if cnt2 + 1:
                    heapq.heappush(heap, (cnt2 + 1, ch2))
                heapq.heappush(heap, (cnt, ch))
            else:
                out.append(ch)
                if cnt + 1:
                    heapq.heappush(heap, (cnt + 1, ch))
        return "".join(out)


if __name__ == "__main__":
    s = Solution()
    for a, b, c in [(1, 1, 7), (7, 1, 0), (7, 1, 3)]:
        t = s.longestDiverseString(a, b, c)
        assert "aaa" not in t and "bbb" not in t and "ccc" not in t
        assert t.count("a") <= a and t.count("b") <= b and t.count("c") <= c
    assert len(s.longestDiverseString(1, 1, 7)) == 8
    assert len(s.longestDiverseString(7, 1, 0)) == 5
    print("OK")
