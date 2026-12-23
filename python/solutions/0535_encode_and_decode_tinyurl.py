"""
Summary: Shorten a URL to a tiny URL and decode it back to the original.
Approach: Assign each new long URL an incrementing id and store both
directions in dictionaries.
Time: O(1) per operation. Space: O(number of URLs).
"""


class Codec:
    def __init__(self):
        self.by_code = {}
        self.by_url = {}

    def encode(self, longUrl: str) -> str:
        if longUrl not in self.by_url:
            code = str(len(self.by_url))
            self.by_url[longUrl] = code
            self.by_code[code] = longUrl
        return "http://tinyurl.com/" + self.by_url[longUrl]

    def decode(self, shortUrl: str) -> str:
        return self.by_code[shortUrl.rsplit("/", 1)[-1]]


if __name__ == "__main__":
    codec = Codec()
    url = "https://leetcode.com/problems/design-tinyurl"
    assert codec.decode(codec.encode(url)) == url
    print("OK")
