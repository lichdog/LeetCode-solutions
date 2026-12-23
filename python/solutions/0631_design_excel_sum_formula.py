"""
Summary: Spreadsheet supporting set, get, and sum formulas over cells and
rectangular ranges, with formulas updating when referenced cells change.
Approach: Store each cell as either a value or a formula (list of referenced
cells); get evaluates formulas recursively, so updates propagate naturally.
Time: O(cells in formula) per get. Space: O(H*W).
"""
from typing import List


class Excel:
    def __init__(self, height: int, width: str):
        self.cells = {}

    def _key(self, row, column):
        return (row, column)

    def set(self, row: int, column: str, val: int) -> None:
        self.cells[self._key(row, column)] = val

    def get(self, row: int, column: str) -> int:
        value = self.cells.get(self._key(row, column), 0)
        if isinstance(value, list):
            return sum(self.get(r, c) for r, c in value)
        return value

    def sum(self, row: int, column: str, numbers: List[str]) -> int:
        refs = []
        for item in numbers:
            if ":" in item:
                start, end = item.split(":")
                for col in range(ord(start[0]), ord(end[0]) + 1):
                    for r in range(int(start[1:]), int(end[1:]) + 1):
                        refs.append((r, chr(col)))
            else:
                refs.append((int(item[1:]), item[0]))
        self.cells[self._key(row, column)] = refs
        return self.get(row, column)


if __name__ == "__main__":
    excel = Excel(3, "C")
    excel.set(1, "A", 2)
    assert excel.sum(3, "C", ["A1", "A1:B2"]) == 4
    excel.set(2, "B", 2)
    assert excel.get(3, "C") == 6
    print("OK")
