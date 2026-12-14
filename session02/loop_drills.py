def sum_evens(limit):
    """Return the sum of even numbers from 1 to limit."""
    total = 0
    for number in range(1, limit + 1):
        if number % 2 == 0:
            total += number
    return total


def is_prime(n):
    """Return True if n is prime, otherwise False."""
    if n < 2:
        return False
    for number in range(2, n):
        if n % number == 0:
            break
    else:
        return True
    return False


def countdown(n):
    """Print numbers from n down to 1, then print Liftoff."""
    while n >= 1:
        print(n)
        n -= 1
    print("Liftoff")


print(sum_evens(100))

for number in range(2, 51):
    if is_prime(number):
        print(number, end=" ")
print()

countdown(3)