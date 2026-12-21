# Hashing with Collision Handling.

size = 10
hash_table = [None] * size

def insert(key):
    index = key % size

    while hash_table[index] is not None:
        index = (index + 1) % size

    hash_table[index] = key

def display():
    for i in range(size):
        print(i, ":", hash_table[i])

insert(25)
insert(35)
insert(45)
insert(15)

display()