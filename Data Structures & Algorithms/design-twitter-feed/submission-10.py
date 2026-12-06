class Twitter:

    def __init__(self):
        self.follows = defaultdict(set)  # Key: userID, value: set()
        self.recent_tweets = {}  # Key: userID, value: [(count, tweetid he posted)]
        self.count = 0
    def postTweet(self, userId: int, tweetId: int) -> None:
        # {1: [10, 20]}
        if userId in self.recent_tweets:
            self.recent_tweets[userId].append((self.count,tweetId))
        else:
            self.recent_tweets[userId] = [(self.count, tweetId)]
        self.count += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        final = []
        if userId in self.recent_tweets:
            final.extend(self.recent_tweets[userId])
        if userId in self.follows:
            for all_follows in self.follows[userId]:  # all follows: ppl1, ppl2
                if all_follows != userId:
                    final.extend(self.recent_tweets[all_follows])
        final.sort(reverse=True)
        actual_return = []
        l = 0
        while l < len(final) and l < 10:
            actual_return.append(final[l][1])
            l += 1
        return actual_return

    def follow(self, followerId: int, followeeId: int) -> None:
        # {1: [2]}
        # if followerId in self.follows:
        #     self.follows[followerId].append(followeeId)
        # else:
        self.follows[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId in self.follows and followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
