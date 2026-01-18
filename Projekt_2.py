"""Kombinat pracuje, oddycha, buduje!"""

class HashBase:

    def __init__(self, capacity = 10):
        self.capacity = capacity

    def _hash(self, key):
        return hash(key) % self.capacity