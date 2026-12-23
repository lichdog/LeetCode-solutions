"""
Iterate over all combinations of the given length from a string of
distinct sorted characters, in lexicographic order.
Approach: generate the combinations once with itertools.combinations
(the string has at most 15 characters) and walk an index through them.
Time: O(C(n, k) * k) build, O(1) per step. Space: O(C(n, k) * k).
"""
from itertools import combinations


class CombinationIterator:
    def __init__(self, characters: str, combinationLength: int):
        self.combos = ["".join(c)
                       for c in combinations(characters, combinationLength)]
        self.index = 0

    def next(self) -> str:
        result = self.combos[self.index]
        self.index += 1
        return result

    def hasNext(self) -> bool:
        return self.index < len(self.combos)


if __name__ == "__main__":
    iterator = CombinationIterator("abc", 2)
    assert iterator.next() == "ab"
    assert iterator.hasNext() is True
    assert iterator.next() == "ac"
    assert iterator.next() == "bc"
    assert iterator.hasNext() is False
    print("OK")
