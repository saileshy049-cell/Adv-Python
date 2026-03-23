class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None


class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}  # key -> node

        # Dummy head & tail
        self.head = Node(0, 0)
        self.tail = Node(0, 0)

        self.head.next = self.tail
        self.tail.prev = self.head

    # Remove node
    def remove(self, node):
        prev = node.prev
        nxt = node.next
        prev.next = nxt
        nxt.prev = prev

    # Insert node at end (most recently used)
    def insert(self, node):
        prev = self.tail.prev
        prev.next = node
        node.prev = prev
        node.next = self.tail
        self.tail.prev = node

    # Get operation
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self.remove(node)
            self.insert(node)  # move to recent
            return node.value
        return -1

    # Put operation
    def put(self, key, value):
        if key in self.cache:
            self.remove(self.cache[key])

        node = Node(key, value)
        self.cache[key] = node
        self.insert(node)

        if len(self.cache) > self.capacity:
            # remove least recently used (head.next)
            lru = self.head.next
            self.remove(lru)
            del self.cache[lru.key]


# -------- Testing --------
lru = LRUCache(2)

lru.put(1, 10)
lru.put(2, 20)
print(lru.get(1))  # 10

lru.put(3, 30)     # removes key 2
print(lru.get(2))  # -1

lru.put(4, 40)     # removes key 1
print(lru.get(1))  # -1
print(lru.get(3))  # 30
print(lru.get(4))  # 40