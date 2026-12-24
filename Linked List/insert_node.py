# Insert node.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data, position):
        new_node = Node(data)

        if position < 0:
            print("Invalid position")
            return

        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return

        current = self.head

        for i in range(position - 1):
            if current is None:
                print("Invalid position")
                return
            current = current.next

        if current is None:
            print("Invalid position")
            return

        new_node.next = current.next
        current.next = new_node

    def display(self):
        current = self.head

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


ll = LinkedList()

ll.insert(10, 0)
ll.insert(20, 1)
ll.insert(30, 2)
ll.insert(15, 1)

ll.display()