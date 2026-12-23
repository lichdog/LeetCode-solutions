"""
A tiny Twitter: post tweets, follow/unfollow, and read the 10 newest tweets
from a user and everyone they follow.
Approach: keep each user's tweets newest-first and merge the relevant lists
with a heap keyed by a global timestamp.
Time: O((f + 10) log f) per feed for f followees. Space: O(tweets + follows).
"""
import heapq
from collections import defaultdict
from typing import List


class Twitter:
    def __init__(self):
        self.time = 0
        self.tweets = defaultdict(list)  # user -> [(time, tweet_id)] newest last
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        heap = []
        for user in self.following[userId] | {userId}:
            posts = self.tweets[user]
            if posts:
                t, tid = posts[-1]
                heap.append((-t, tid, user, len(posts) - 1))
        heapq.heapify(heap)
        feed = []
        while heap and len(feed) < 10:
            _, tid, user, idx = heapq.heappop(heap)
            feed.append(tid)
            if idx > 0:
                t, tid = self.tweets[user][idx - 1]
                heapq.heappush(heap, (-t, tid, user, idx - 1))
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)


if __name__ == "__main__":
    tw = Twitter()
    tw.postTweet(1, 5)
    assert tw.getNewsFeed(1) == [5]
    tw.follow(1, 2)
    tw.postTweet(2, 6)
    assert tw.getNewsFeed(1) == [6, 5]
    tw.unfollow(1, 2)
    assert tw.getNewsFeed(1) == [5]
    print("OK")
