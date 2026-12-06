class LRUCache:
    from collections import OrderedDict
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache_store = OrderedDict()

    def get(self, key: int) -> int:
        
        if key in self.cache_store:
            self.cache_store.move_to_end(key, last=True)
            return self.cache_store[key]
        return -1

    def put(self, key: int, value: int) -> None:
        if key in self.cache_store:
            self.cache_store[key] = value
            self.cache_store.move_to_end(key, last=True)
        else:
            if len(self.cache_store) >= self.capacity:
                self.cache_store.popitem(last=False)
                self.cache_store[key] = value
            else:
                self.cache_store[key] = value
        