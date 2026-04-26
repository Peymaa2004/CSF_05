#Task 4: Practical Problem Using Queue

class Queue:
    def __init__(self):   
        self.items = []

    def enqueue(self, item):
        self.items.append(item)

    def dequeue(self):
        if not self.is_empty():
            return self.items.pop(0)
        else:
            return "Queue is empty"        # Use a queue to simulate a customer service system.

    def front(self):
        if not self.is_empty():
            return self.items[0]
        else:
            return "Queue is empty"

    def is_empty(self):
        return len(self.items) == 0

    def display(self):
        return self.items


customer_queue = Queue()                   #Add customers to the queue     

customer_queue.enqueue("Pema")
customer_queue.enqueue("Kunzang")
customer_queue.enqueue("Rinchen")

print("Customers waiting:")
print(customer_queue.display())

served_customer = customer_queue.dequeue()   #Serve customers in FIFO order
print("Serving customer:", served_customer)

print("Remaining queue:")
print(customer_queue.display())

while not customer_queue.is_empty():
    print("Serving customer:", customer_queue.dequeue())
    print("Remaining queue:", customer_queue.display())