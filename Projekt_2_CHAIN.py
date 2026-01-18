#Łańcuchowe

from Projekt_2 import HashBase

class HashChain(HashBase):

    def __init__(self, capacity = 10):
        super().__init__(capacity)
        self.table = [[] for _ in range(capacity)]

    def insert(self, key, value):

        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return

        bucket.append(key, value)

    def search(self, key):

        index = self._hash(key)
        bucket = self.table[index]

        for k, v in bucket:
            if k == key:
                return v
        return None

    def delete(self, key):

        index = self._hash(key)
        bucket = self.table[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                return True

        return False