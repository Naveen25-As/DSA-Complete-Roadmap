# Factorial Using Recursion.

def factorial(n):

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


number = 5

if number < 0:
    print("Factorial is not defined for negative numbers")
else:
    result = factorial(number)
    print("Factorial of", number, "is:", result)