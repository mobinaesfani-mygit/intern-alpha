def fizz_custom(n: int,a: int = 3,b: int = 5, word_a: str = "Fizz", word_b: str = "Buzz") -> str:

    if n % a == 0 and n % b == 0:
        return word_a + word_b

    elif n % a == 0:
        return word_a

    elif n % b == 0:
        return word_b

    else:
        return str(n)



for number in range(1, 31):
    print(fizz_custom(number, a=2, b=7, word_a="Hip", word_b="Hop"))



import time


def is_prime_v1(n: int) -> bool:
    if n < 2:
        return False

    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def is_prime(n: int) -> bool:
    if n < 2:
        return False

    i = 2

    while i * i <= n:
        if n % i == 0:
            return False
        i += 1

    return True


def measure_time(func, n, repeats=3):
    start = time.perf_counter()

    for _ in range(repeats):
        result = func(n)

    end = time.perf_counter()

    return result, (end - start) / repeats


numbers = [10_007, 100_003, 1_000_003, 10_000_019]

print("Prime Number Benchmark")
print("-" * 75)
print(f"{'Number':<15}{'O(n)':<18}{'O(sqrt n)':<18}{'Ratio':<12}")

for n in numbers:
    result_v1, time_v1 = measure_time(is_prime_v1, n)
    result_fast, time_fast = measure_time(is_prime, n)

    ratio = time_v1 / time_fast if time_fast > 0 else 0

    assert result_v1 == result_fast

    print(
        f"{n:<15}"
        f"{time_v1:<18.6f}"
        f"{time_fast:<18.6f}"
        f"{ratio:<12.2f}"
    )    


assert fizz_custom(3) == "Fizz"
assert fizz_custom(5) == "Buzz"
assert fizz_custom(15) == "FizzBuzz"

assert fizz_custom(14, a=2, b=7, word_a="Hip", word_b="Hop") == "HipHop"

print("FizzBuzz tests passed!")    