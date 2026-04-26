#Part D: List Manipulation Functions
#Task 6: Add Manipulation Functions

class Node:
    def __init__(self, data):   # constructor fixed
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):         # constructor fixed
        self.head = None

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:       # if list is empty
            self.head = new_node
            return
        temp = self.head
        while temp.next:        # move to last node
            temp = temp.next
        temp.next = new_node    # attach new node

    def display(self):
        temp = self.head
        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next
        print("None")

    def count_nodes(self):
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count

    def find_middle(self):
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow.data if slow else None

    def reverse_list(self):
        prev = None
        current = self.head
        while current:
            nxt = current.next
            current.next = prev
            prev = current
            current = nxt
        self.head = prev


# Test
ll = LinkedList()

ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_end(40)

print("Linked List:")
ll.display()

print("Number of nodes:", ll.count_nodes())
print("Middle element:", ll.find_middle())

ll.reverse_list()
print("Reversed list:")
ll.display()