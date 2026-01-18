#OPEN

from Projekt_2 import HashBase

class HashOpen(HashBase):

    TOMBSTONE = (-1)

    def __init__(self, capacity = 10):
        super().__init__(capacity)
        self.table = [None] * capacity

    def insert(self, key, value):

        index = self._hash(key)
        start = index

        while True:
            slot = self.table[index]

            if slot is None or slot is self.TOMBSTONE or slot[0] == key:
                self.table[index] = (key, value)
                return

            index = (index + 1) % self.capacity
            if index == start:
                raise OverflowError("Full")

    def search(self, key):

        index = self._hash(key)
        start = index

        while True:
            slot = self.table[index]

            if slot is None:
                return None
            if slot is not self.TOMBSTONE and slot[0] == key:
                return slot[1]

            index = (index + 1) % self.capacity
            if index == start:
                return None

    def delete(self, key):
        if key < 0:
            raise TypeError("key -> positive!")

        index = self._hash(key)
        start = index

        while True:
            slot = self.table[index]

            if slot is None:
                return False
            if slot is not self.TOMBSTONE and slot[0] == key:
                self.table[index] = self.TOMBSTONE
                return True

            index = (index + 1) % self.capacity
            if index == start:
                return False