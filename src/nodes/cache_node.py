from collections import OrderedDict

class CacheNode:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.store = OrderedDict()

    def get(self, key):
        if key in self.store:
            val, state = self.store.pop(key)
            self.store[key] = (val, state)
            return val
        return None

    def put(self, key, value):
        if key in self.store:
            _, _ = self.store.pop(key)
        elif len(self.store) >= self.capacity:
            self.store.popitem(last=False)
        self.store[key] = (value, 'M')

    def invalidate(self, key):
        if key in self.store:
            val, _ = self.store.pop(key)
            self.store[key] = (val, 'I')

    def metrics(self):
        return {'size': len(self.store), 'capacity': self.capacity}
