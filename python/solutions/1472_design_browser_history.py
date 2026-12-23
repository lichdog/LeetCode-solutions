"""
Browser history: visit a page (dropping forward history), step back/forward.
Approach: list of pages plus a current index; visit truncates the tail.
Time: O(1) amortised per operation. Space: O(n).
"""
from typing import List


class BrowserHistory:
    def __init__(self, homepage: str):
        self.pages: List[str] = [homepage]
        self.pos = 0

    def visit(self, url: str) -> None:
        del self.pages[self.pos + 1:]
        self.pages.append(url)
        self.pos += 1

    def back(self, steps: int) -> str:
        self.pos = max(0, self.pos - steps)
        return self.pages[self.pos]

    def forward(self, steps: int) -> str:
        self.pos = min(len(self.pages) - 1, self.pos + steps)
        return self.pages[self.pos]


if __name__ == "__main__":
    h = BrowserHistory("leetcode.com")
    h.visit("google.com"); h.visit("facebook.com"); h.visit("youtube.com")
    assert h.back(1) == "facebook.com"
    assert h.back(1) == "google.com"
    assert h.forward(1) == "facebook.com"
    h.visit("linkedin.com")
    assert h.forward(2) == "linkedin.com"
    assert h.back(2) == "google.com"
    assert h.back(7) == "leetcode.com"
    print("OK")
