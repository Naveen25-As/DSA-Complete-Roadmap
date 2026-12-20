# Basic Hashing Programs.

hash_table = [None] * 10

def insert(key):
    index = key % 10
    hash_table[index] = key

def display():
    for i in range(len(hash_table)):
        print(i, ":", hash_table[i])

insert(25)
insert(32)
insert(45)
insert(18)

display()