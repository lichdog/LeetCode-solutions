"""
Seat students maximising distance to the nearest seated student (ties go
to the smallest seat); students may leave.
Approach: keep sorted occupied seats; evaluate the two ends and the
midpoint of each gap.
Time: O(n) per operation. Space: O(n).
"""
import bisect


class ExamRoom:
    def __init__(self, n: int):
        self.n = n; self.seats = []

    def seat(self) -> int:
        if not self.seats:
            self.seats.append(0); return 0
        best_seat, best_dist = 0, self.seats[0]
        for a, b in zip(self.seats, self.seats[1:]):
            d = (b - a)//2
            if d > best_dist:
                best_dist, best_seat = d, a + d
        if self.n - 1 - self.seats[-1] > best_dist:
            best_seat = self.n - 1
        bisect.insort(self.seats, best_seat)
        return best_seat

    def leave(self, p: int) -> None:
        self.seats.remove(p)


if __name__ == "__main__":
    room = ExamRoom(10)
    assert [room.seat() for _ in range(4)] == [0, 9, 4, 2]
    room.leave(4)
    assert room.seat() == 5
    print("OK")
