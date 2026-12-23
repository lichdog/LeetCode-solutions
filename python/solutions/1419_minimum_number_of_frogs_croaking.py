"""
Minimum frogs croaking "croak" in order, possibly overlapping; -1 if the
sound sequence is impossible.
Approach: count frogs at each stage of the word; a letter needs a frog
waiting from the previous stage.
Time: O(n). Space: O(1).
"""


class Solution:
    def minNumberOfFrogs(self, croakOfFrogs: str) -> int:
        stage = {c: 0 for c in "croak"}
        frogs = busy = 0
        prev = {"r": "c", "o": "r", "a": "o", "k": "a"}
        for ch in croakOfFrogs:
            if ch == "c":
                busy += 1
                frogs = max(frogs, busy)
            else:
                if stage[prev[ch]] == 0:
                    return -1
                stage[prev[ch]] -= 1
                if ch == "k":
                    busy -= 1
            if ch != "k":
                stage[ch] += 1
        return frogs if busy == 0 else -1


if __name__ == "__main__":
    s = Solution()
    assert s.minNumberOfFrogs("croakcroak") == 1
    assert s.minNumberOfFrogs("crcoakroak") == 2
    assert s.minNumberOfFrogs("croakcrook") == -1
    print("OK")
