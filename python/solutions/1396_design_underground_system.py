"""
Track check-ins/check-outs and report average travel time between stations.
Approach: map id -> (station, time) while travelling; accumulate total time
and trip count per (start, end) pair.
Time: O(1) per operation. Space: O(active + routes).
"""
from collections import defaultdict


class UndergroundSystem:
    def __init__(self):
        self.travelling = {}
        self.routes = defaultdict(lambda: [0, 0])  # total time, trips

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.travelling[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start, t0 = self.travelling.pop(id)
        rec = self.routes[(start, stationName)]
        rec[0] += t - t0
        rec[1] += 1

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        total, trips = self.routes[(startStation, endStation)]
        return total / trips


if __name__ == "__main__":
    u = UndergroundSystem()
    u.checkIn(45, "Leyton", 3); u.checkIn(32, "Paradise", 8); u.checkIn(27, "Leyton", 10)
    u.checkOut(45, "Waterloo", 15); u.checkOut(27, "Waterloo", 20); u.checkOut(32, "Cambridge", 22)
    assert abs(u.getAverageTime("Paradise", "Cambridge") - 14.0) < 1e-9
    assert abs(u.getAverageTime("Leyton", "Waterloo") - 11.0) < 1e-9
    u.checkIn(10, "Leyton", 24); u.checkOut(10, "Waterloo", 38)
    assert abs(u.getAverageTime("Leyton", "Waterloo") - 12.0) < 1e-9
    print("OK")
