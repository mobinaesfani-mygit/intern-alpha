# task 02.7.A


#O(2n)
def is_prime(n: int) -> bool:
    """Return True if n is a prime number; otherwise return False."""
    if n < 2:
        return False

    divisor = 2
    while divisor * divisor <= n:
        if n % divisor == 0:
            return False
        divisor += 1

    return True

#O(n)
def gcd(a: int, b: int) -> int:
    """Return the greatest common divisor of a and b."""
    a = abs(a)
    b = abs(b)

    while b != 0:
        a, b = b, a % b

    return a

#O(logn)
def reverse_number(n: int) -> int:
    """Return the digits of n in reverse order using % and //."""
    sign = -1 if n < 0 else 1
    n = abs(n)
    reversed_n = 0

    while n > 0:
        digit = n % 10
        reversed_n = reversed_n * 10 + digit
        n //= 10

    return sign * reversed_n

#O(3n)
def fizzbuzz(n: int) -> str:
    """Return FizzBuzz for n, or the number as a string."""
    if n % 3 == 0 and n % 5 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)

#O(n**2)
def count_vowels(text: str) -> int:
    """Return the number of English vowels in text."""
    vowels = "aeiou"
    count = 0

    for char in text.lower():
        if char in vowels:
            count += 1

    return count


assert is_prime(2) is True
assert is_prime(17) is True


assert gcd(48, 18) == 6
assert gcd(-24, 18) == 6


assert reverse_number(1234) == 4321
assert reverse_number(1200) == 21


assert fizzbuzz(3) == "Fizz"
assert fizzbuzz(5) == "Buzz"


assert count_vowels("Hello World") == 3
assert count_vowels("PYTHON") == 1


print("All tests passed.")