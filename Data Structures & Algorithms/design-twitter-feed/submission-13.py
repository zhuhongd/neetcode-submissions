class Twitter:

    def __init__(self):
        self.tweet_post = defaultdict(list)     # {userid: [(1, tweetID1), (2, tweetID2]}
        self.follows = defaultdict(list)        # {followeriD: [followeeID (people he/she followed)]}
        self.priority = 0
    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_post[userId].append((self.priority, tweetId))
        self.priority += 1 

    def getNewsFeed(self, userId: int) -> List[int]:
        import heapq
        temp_posts = []     
        for every_single_person in self.follows[userId]: #each follower
            if every_single_person in self.tweet_post: 
                temp_posts.extend(self.tweet_post[every_single_person])
        if userId in self.tweet_post:
            temp_posts.extend(self.tweet_post[userId])
        
        heapq.heapify(temp_posts)
        ten_smallest = heapq.nlargest(10, temp_posts)
        final = []
        for i in ten_smallest:
            final.append(i[-1])
        return final
        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId and followeeId not in self.follows[followerId]:
            self.follows[followerId].append(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.follows[followerId]:
            self.follows[followerId].remove(followeeId)
