# Fibonacci Series Using Recursion.

def fibonacci(n):

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


terms = 8

print("Fibonacci Series:")

for i in range(terms):
    print(fibonacci(i), end=" ")