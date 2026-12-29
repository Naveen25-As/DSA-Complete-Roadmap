# Merge two sorted linked lists into one sorted linked list.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def merge(list1, list2):
    dummy = Node(0)
    current = dummy

    while list1 and list2:
        if list1.data <= list2.data:
            current.next = list1
            list1 = list1.next
        else:
            current.next = list2
            list2 = list2.next

        current = current.next

    current.next = list1 if list1 else list2

    return dummy.next


def display(head):
    while head:
        print(head.data, end=" -> ")
        head = head.next

    print("None")


list1 = Node(10)
list1.next = Node(30)
list1.next.next = Node(50)

list2 = Node(20)
list2.next = Node(40)
list2.next.next = Node(60)

result = merge(list1, list2)

display(result)