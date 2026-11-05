
import time
from unittest.mock import patch


# Part 1: Max / Min without built-ins (Running Best)

# O(n), n = number of digits
def max_digit(number: int) -> int:
    """Return the largest digit of a non-negative integer."""
    best = -1
    for ch in str(number):
        d = int(ch)
        if d > best:
            best = d
    return best


assert max_digit(47291) == 9
assert max_digit(0) == 0  # edge: zero
assert max_digit(583104) == 8


# O(k), k = number of inputs
def read_min_max() -> tuple[float, float] | None:
    """Read numbers until 'done'; return (min, max) or None if empty."""
    lo = None
    hi = None
    while True:
        raw = input("number (or done): ").strip().lower()
        if raw == "done":
            break
        x = float(raw)
        if lo is None or x < lo:
            lo = x
        if hi is None or x > hi:
            hi = x
    if lo is None:
        return None
    return lo, hi


with patch("builtins.input", side_effect=["3", "-2", "10.5", "done"]):
    assert read_min_max() == (-2.0, 10.5)
with patch("builtins.input", side_effect=["done"]):
    assert read_min_max() is None  


# Part 2: digits, characters, ranges

# O(d)
def digit_sum(number: int) -> int:
    """Sum of the digits of an integer (sign ignored)."""
    total = 0
    for ch in str(abs(number)):
        total += int(ch)
    return total


assert digit_sum(-4096) == 19  
assert digit_sum(0) == 0  


# O(len(text))
def count_char(text: str, target: str) -> int:
    """Count occurrences of a single character, case-insensitive."""
    count = 0
    for ch in text.lower():
        if ch == target.lower():
            count += 1
    return count


assert count_char("Banana", "a") == 3
assert count_char("", "a") == 0  


# O(stop - start)
def mean_of_range(start: int, stop: int) -> float:
    """Average of all integers in range(start, stop)."""
    total = 0
    n = 0
    for k in range(start, stop):
        total += k
        n += 1
    return total / n if n else 0.0


assert mean_of_range(1, 11) == 5.5
assert mean_of_range(5, 5) == 0.0 


# O(1000), constant for the fixed range
def count_div7_not5() -> int:
    """Count numbers in 1..1000 that are divisible by 7 but not by 5."""
    count = 0
    for n in range(1, 1001):
        if n % 7 == 0 and n % 5 != 0:
            count += 1
    return count


assert count_div7_not5() == 114
assert count_div7_not5() == sum(1 for n in range(1, 1001) if n % 7 == 0 and n % 5)


# Part 3: primes and divisors

# O(n)
def is_prime_v1(n: int) -> bool:
    """Check primality by trying every divisor from 2 to n-1."""
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:
            return False
    return True


assert is_prime_v1(97) and not is_prime_v1(25)
assert not is_prime_v1(1) and not is_prime_v1(0) 
assert not is_prime_v1(-5)  


# O(sqrt n)
def first_divisor(n: int) -> int:
    """Return the smallest divisor > 1 of n (n itself if n is prime). n >= 2."""
    for d in range(2, n):
        if d * d > n:
            break
        if n % d == 0:
            return d
    return n


assert first_divisor(91) == 7
assert first_divisor(97) == 97
assert first_divisor(2) == 2  


# O(sqrt n)
def is_prime(n: int) -> bool:
    """Return True if n is prime. Trial division up to sqrt(n), odd divisors only."""
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0:
        return False
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


assert [k for k in (0, 1, 2, 3, 4, 9, 17, 25, 97) if is_prime(k)] == [2, 3, 17, 97]
assert is_prime(1_000_003)  
assert not is_prime(-7) 


# O(n)
def count_ops_prime_v1(n: int) -> int:
    """Count loop iterations of the naive primality check (v1)."""
    ops = 0
    for d in range(2, n):
        ops += 1
        if n % d == 0:
            break
    return ops


assert count_ops_prime_v1(2) == 0  
assert count_ops_prime_v1(101) == 99


# O(sqrt n)
def count_ops_prime_v2(n: int) -> int:
    """Count loop iterations of the sqrt-bounded primality check (v2)."""
    ops = 0
    d = 2
    while d * d <= n:
        ops += 1
        if n % d == 0:
            break
        d += 1
    return ops


assert count_ops_prime_v2(1) == 0  
assert count_ops_prime_v2(101) == 9
assert count_ops_prime_v2(1_000_003) < count_ops_prime_v1(1_000_003) 


# O(n log log n)
def primes_up_to(n: int) -> list[int]:
    """Sieve of Eratosthenes: all primes <= n."""
    if n < 2:
        return []
    is_p = [True] * (n + 1)
    is_p[0] = is_p[1] = False
    p = 2
    while p * p <= n:
        if is_p[p]:
            for multiple in range(p * p, n + 1, p):
                is_p[multiple] = False
        p += 1
    return [k for k in range(n + 1) if is_p[k]]


assert primes_up_to(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
assert primes_up_to(0) == []  
assert primes_up_to(2) == [2]


# O(n) for v1 + O(sqrt n) for v2
def benchmark_is_prime(n: int = 1_000_003) -> str:
    """Time is_prime_v1 vs is_prime on n and return the report line."""
    start = time.perf_counter()
    r1 = is_prime_v1(n)
    mid = time.perf_counter()
    r2 = is_prime(n)
    end = time.perf_counter()
    assert r1 == r2
    return f"v1: {mid - start:.4f} s   v2: {end - mid:.6f} s"


assert benchmark_is_prime(1).startswith("v1: ")  
assert "v2: " in benchmark_is_prime()  


# Part 4: numbers, gcd / lcm, FizzBuzz

# O(d)
def reverse_number(n: int) -> int:
    """Reverse the digits of a non-negative integer using arithmetic only."""
    result = 0
    while n > 0:
        last = n % 10
        result = result * 10 + last
        n //= 10
    return result


assert reverse_number(4096) == 6904
assert reverse_number(1200) == 21  
assert reverse_number(0) == 0  


# O(d)
def is_palindrome_number(n: int) -> bool:
    """True if n reads the same backwards (non-negative integers)."""
    return n == reverse_number(n)


assert is_palindrome_number(12321)
assert not is_palindrome_number(123)
assert is_palindrome_number(0) 


# O(d)
def is_armstrong(n: int) -> bool:
    """True if n equals the sum of its digits each raised to the number of digits."""
    digits = str(n)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    return total == n


assert is_armstrong(153)
assert is_armstrong(9474)
assert not is_armstrong(100)
assert is_armstrong(0)  


# O(log min(a, b))
def gcd(a: int, b: int) -> int:
    """Greatest common divisor using Euclid's algorithm."""
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


assert gcd(48, 18) == 6
assert gcd(17, 5) == 1
assert gcd(0, 9) == 9  
assert gcd(-48, 18) == 6  
assert gcd(1071, 462) == 21


# O(log min(a, b))
def lcm(a: int, b: int) -> int:
    """Least common multiple."""
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // gcd(a, b)


assert lcm(4, 6) == 12
assert lcm(0, 5) == 0  
assert lcm(-4, 6) == 12 


# O(1)
def fizzbuzz(n: int) -> str:
    """Return the FizzBuzz word for a single number."""
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


assert [fizzbuzz(k) for k in (1, 3, 5, 15)] == ["1", "Fizz", "Buzz", "FizzBuzz"]
assert fizzbuzz(0) == "FizzBuzz"  


# O(1)
def fizzbuzz_v2(n: int) -> str:
    """Build the word piece by piece; easy to extend with new rules."""
    word = ""
    if n % 3 == 0:
        word += "Fizz"
    if n % 5 == 0:
        word += "Buzz"
    if n % 7 == 0:
        word += "Bazz"
    return word or str(n)


assert fizzbuzz_v2(21) == "FizzBazz"
assert fizzbuzz_v2(105) == "FizzBuzzBazz"
assert fizzbuzz_v2(8) == "8"
assert fizzbuzz_v2(0) == "FizzBuzzBazz"  


# Part 5: Task 02.5.A functions

# O(sqrt n)
def count_divisors(n: int) -> int:
    """Number of positive divisors of n, counting only up to sqrt(n).

    For a perfect square the middle divisor is counted once (e.g. 36 -> 9).
    Returns 0 for n <= 0.
    """
    if n <= 0:
        return 0
    count = 0
    d = 1
    while d * d <= n:
        if n % d == 0:
            count += 1 if d * d == n else 2
        d += 1
    return count


assert count_divisors(36) == 9  
assert count_divisors(1) == 1  
assert count_divisors(0) == 0  
assert count_divisors(-12) == 0  
assert count_divisors(1_000_000) == 49  


# O(limit * sqrt(limit))
def sum_of_primes(limit: int) -> int:
    """Sum of all primes strictly less than limit, using is_prime."""
    total = 0
    for k in range(2, limit):
        if is_prime(k):
            total += k
    return total


assert sum_of_primes(10) == 17
assert sum_of_primes(2) == 0  
assert sum_of_primes(0) == 0 
assert sum_of_primes(100) == 1060


# O(d * log n)
def digital_root(n: int) -> int:
    """Repeatedly sum the digits until one digit remains (9875 -> 29 -> 11 -> 2)."""
    n = abs(n)
    while n >= 10:
        n = digit_sum(n)
    return n


assert digital_root(9875) == 2
assert digital_root(0) == 0  
assert digital_root(-9875) == 2  
assert digital_root(10**18) == 1  


# O(steps), steps grows roughly like log n
def collatz_steps(n: int) -> int:
    """Steps to reach 1: n even -> n/2, n odd -> 3n+1. Requires n >= 1."""
    if n < 1:
        raise ValueError("n must be >= 1")
    steps = 0
    while n != 1:
        if n % 2 == 0:
            n //= 2
        else:
            n = 3 * n + 1
        steps += 1
    return steps


assert collatz_steps(27) == 111
assert collatz_steps(1) == 0  
assert collatz_steps(6) == 8
try:
    collatz_steps(0)  
except ValueError:
    pass
else:
    raise AssertionError("collatz_steps(0) should raise ValueError")


# O(log min(num, den))
def simplify_fraction(num: int, den: int) -> str:
    """Reduce a fraction with gcd: (18, 48) -> "3/8"; den == 0 -> "undefined"."""
    if den == 0:
        return "undefined"
    if den < 0:
        num, den = -num, -den
    g = gcd(num, den)
    return f"{num // g}/{den // g}"


assert simplify_fraction(18, 48) == "3/8"
assert simplify_fraction(5, 0) == "undefined" 
assert simplify_fraction(-18, 48) == "-3/8" 
assert simplify_fraction(0, 5) == "0/1"  



print("classics ok")
