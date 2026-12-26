# Reverse a linked list.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def reverse(head):
    previous = None
    current = head

    while current:
        next_node = current.next
        current.next = previous
        previous = current
        current = next_node

    return previous


def display(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next

    print("None")


head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

print("Original:")
display(head)

head = reverse(head)

print("Reversed:")
display(head)