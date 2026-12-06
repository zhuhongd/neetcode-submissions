class TimeMap:

    def __init__(self):
        self.TimeMap = {} # {"alice": [["happy", 1], ["sad", 3]]}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.TimeMap:
            self.TimeMap[key] = [[value, timestamp]]
        else:
            self.TimeMap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        count_position = ""

        if key in self.TimeMap:
            l = 0
            r = len(self.TimeMap[key]) - 1
            values = self.TimeMap[key]
            # [['happy', 1], ['sad', 3], ['hap', 5]], 2,  
            # print(values)
            while l <= r:
                mid = (l + r) // 2
                # print(mid)
                # print(values)
                # l += 1
                # r -= 1
                if values[mid][1] == timestamp:
                    return values[mid][0]
                elif values[mid][1] > timestamp:
                    r = mid - 1
                elif values[mid][1] < timestamp:
                    count_position = values[mid][0]
                    l = mid + 1

            # for values in self.TimeMap[key]:
            #     if values[1] <= timestamp and abs(values[1] - timestamp) < count:
            #         count = abs(values[1] - timestamp)
            #         count_position = values[0]
            # print(self.TimeMap[key])
        return count_position

        
