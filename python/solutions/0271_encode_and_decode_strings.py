"""
Encode a list of strings into one string and decode it back losslessly.
Approach: prefix each string with its length and a '#' delimiter, so any characters survive the round trip.
Time: O(total length). Space: O(total length).
"""
from typing import List


class Codec:
    def encode(self, strs: List[str]) -> str:
        return "".join(f"{len(s)}#{s}" for s in strs)

    def decode(self, s: str) -> List[str]:
        result = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            length = int(s[i:j])
            result.append(s[j + 1:j + 1 + length])
            i = j + 1 + length
        return result


if __name__ == "__main__":
    codec = Codec()
    assert codec.decode(codec.encode(["Hello", "World"])) == ["Hello", "World"]
    assert codec.decode(codec.encode([""])) == [""]
    assert codec.decode(codec.encode(["a#b", "12", ""])) == ["a#b", "12", ""]
    print("OK")
