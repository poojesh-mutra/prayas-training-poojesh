
def sum_evens(limit):
    """to find the sum of even numbers from 1 to limit."""

    total = 0

    for num in range(1, limit + 1):

        # Skip odd numbers
        if num % 2 != 0:
            continue

        # Add even numbers
        total += num

    return total


# 2. Check whether a number is prime
def is_prime(n):
    """Check whether a number is prime."""

    # Numbers less than 2 are not prime
    if n < 2:
        return False

    # Check if n is divisible by another number
    for i in range(2, n):
        if n % i == 0:
            break
    else:
        # Runs when the loop finishes without break
        return True

    return False


# 3. Countdown using while loop
def countdown(n):
    """Print numbers from n down to 1, then Liftoff."""

    while n >= 1:
        print(n)
        n -= 1  # Decrease n by 1

    print("Liftoff!")


# Test 1: Sum of even numbers
print(sum_evens(100))

# Test 2: Print prime numbers from 2 to 49
for num in range(2, 50):
    if is_prime(num):
        print(num, end=" ")
        git log --oneline
print()

# Test 3: Countdown
countdown(3)

