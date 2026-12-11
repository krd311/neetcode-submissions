class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.cache = defaultdict()

        self.capacity = capacity

        self.head = Node(0,0)
        self.tail = Node(0,0)

        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev

    def placeAtEnd(self, node):
            node.prev = self.tail.prev
            node.next = self.tail
            self.tail.prev.next = node
            self.tail.prev = node
    
    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        else:
            ret = self.cache[key]
            val = ret.val
            self.remove(ret)
            self.placeAtEnd(ret)

            return val



    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.remove(self.cache[key])
            self.placeAtEnd(self.cache[key])
        else:
            if len(self.cache) < self.capacity:
                newNode = Node(key, value)
                self.cache[key] = newNode
                self.placeAtEnd(newNode)
            else:
                newNode = Node(key,value)
                next = self.head.next
                self.remove(next)
                del self.cache[next.key]
                self.placeAtEnd(newNode)
                self.cache[key] = newNode

