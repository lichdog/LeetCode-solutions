"""
Make folder names unique by appending (k) with the smallest k that works.
Approach: remember used names and the next suffix to try per base name.
Time: O(n) amortised. Space: O(n).
"""
from typing import List


class Solution:
    def getFolderNames(self, names: List[str]) -> List[str]:
        used, next_suffix, out = set(), {}, []
        for name in names:
            candidate = name
            k = next_suffix.get(name, 1)
            while candidate in used:
                candidate = f"{name}({k})"
                k += 1
            next_suffix[name] = k
            used.add(candidate)
            out.append(candidate)
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.getFolderNames(["pes", "fifa", "gta", "pes(2019)"]) == ["pes", "fifa", "gta", "pes(2019)"]
    assert s.getFolderNames(["gta", "gta(1)", "gta", "avalon"]) == ["gta", "gta(1)", "gta(2)", "avalon"]
    assert s.getFolderNames(["onepiece", "onepiece(1)", "onepiece(2)", "onepiece(3)", "onepiece"]) == [
        "onepiece", "onepiece(1)", "onepiece(2)", "onepiece(3)", "onepiece(4)"]
    assert s.getFolderNames(["wano", "wano", "wano", "wano"]) == ["wano", "wano(1)", "wano(2)", "wano(3)"]
    assert s.getFolderNames(["kaido", "kaido(1)", "kaido", "kaido(1)"]) == ["kaido", "kaido(1)", "kaido(2)", "kaido(1)(1)"]
    print("OK")
