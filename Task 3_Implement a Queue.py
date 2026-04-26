#Part B: Queue Implementation and Application
#Task 3: Implement a Queue

class Queue:
    def __init__(self):   # implementing a queue using a list.
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            return "Queue is empty"

    def front(self):
        if not self.is_empty():
            return self.items[0]
        else:
            return "Queue is empty"

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        return self.items
    

queue = Queue()

queue.enqueue(100)
queue.enqueue(200)
queue.enqueue(300)

print("Queue after enqueue:")
print(queue.display())

print("Front element:", queue.front())

print("Dequeued element:", queue.dequeue())

print("Queue after dequeue:")
print(queue.display())