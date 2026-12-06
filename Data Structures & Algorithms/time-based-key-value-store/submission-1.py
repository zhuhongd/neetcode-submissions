class TimeMap:

    def __init__(self):
        self.TimeMap = {} # {"alice": [["happy", 1], ["sad", 3]]}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.TimeMap:
            self.TimeMap[key] = [[value, timestamp]]
        else:
            self.TimeMap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        count = float('inf')
        count_position = ""


        if key in self.TimeMap:
            for values in self.TimeMap[key]:
                if values[1] <= timestamp and abs(values[1] - timestamp) < count:
                    count = abs(values[1] - timestamp)
                    count_position = values[0]
        return count_position

        
