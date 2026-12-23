"""
For each day's price, how many consecutive days up to today had price at
most today's.
Approach: monotonic decreasing stack of (price, span), merging spans of
popped lower-or-equal prices.
Time: O(1) amortised per call. Space: O(n).
"""


class StockSpanner:
    def __init__(self):
        self.stack = []

    def next(self, price: int) -> int:
        span = 1
        while self.stack and self.stack[-1][0] <= price:
            span += self.stack.pop()[1]
        self.stack.append((price, span))
        return span


if __name__ == "__main__":
    sp = StockSpanner()
    assert [sp.next(p) for p in [100,80,60,70,60,75,85]] == \
        [1,1,1,2,1,4,6]
    print("OK")
