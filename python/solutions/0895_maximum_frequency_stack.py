"""
Stack that pops the most frequent element (ties: most recently pushed
among those).
Approach: group elements by their current frequency in stacks; track
the maximum frequency.
Time: O(1) per operation. Space: O(n).
"""
from collections import Counter, defaultdict


class FreqStack:
    def __init__(self):
        self.freq = Counter()
        self.groups = defaultdict(list)
        self.max_freq = 0

    def push(self, val: int) -> None:
        self.freq[val] += 1
        f = self.freq[val]
        self.max_freq = max(self.max_freq, f)
        self.groups[f].append(val)

    def pop(self) -> int:
        val = self.groups[self.max_freq].pop()
        self.freq[val] -= 1
        if not self.groups[self.max_freq]:
            self.max_freq -= 1
        return val


if __name__ == "__main__":
    st = FreqStack()
    for v in [5,7,5,7,4,5]:
        st.push(v)
    assert [st.pop() for _ in range(4)] == [5,7,5,4]
    print("OK")
