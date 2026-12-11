# Sum of Digits Using Recursion.

def sum_of_digits(n):

    n = abs(n)

    # Base case
    if n == 0:
        return 0

    # Recursive case
    return (n % 10) + sum_of_digits(n // 10)


number = 1234

result = sum_of_digits(number)

print("Number:", number)
print("Sum of digits:", result)