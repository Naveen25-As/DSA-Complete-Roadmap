# Quadratic Probing.

size = 10
hash_table = [None] * size

def insert(key):
    index = key % size
    i = 0

    while hash_table[(index + i * i) % size] is not None:
        i += 1

    hash_table[(index + i * i) % size] = key

def display():
    for i in range(size):
        print(i, ":", hash_table[i])

insert(25)
insert(35)
insert(45)

display()