# Implement a queue using collections.deque

from collections import deque


class Queue:
    def __init__(self):
        self.items = deque()

    def enqueue(self, value):
        self.items.append(value)
        print(value, "added to queue")

    def dequeue(self):
        if self.is_empty():
            return "Queue is empty"

        return self.items.popleft()

    def front(self):
        if self.is_empty():
            return "Queue is empty"

        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        print("Queue:", list(self.items))


queue = Queue()

queue.enqueue(10)
queue.enqueue(20)
queue.enqueue(30)

queue.display()

print("Front element:", queue.front())
print("Removed:", queue.dequeue())

queue.display()

