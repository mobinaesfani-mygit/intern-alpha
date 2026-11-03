from toolkit import tip_breakdown, text_stats

# tip_breakdown

assert tip_breakdown(100, 10, 2) == (10.0, 110.0, 55.0)
assert tip_breakdown(0, 15, 3) == (0.0, 0.0, 0.0)
assert tip_breakdown(50, 20, 0) is None
assert tip_breakdown(80, 0, 4) == (0.0, 80.0, 20.0)

# text_stats
# Tuple indexes:
# [0] characters, [1] characters without spaces, [2] word count
# [3] average word length, [4] longest word, [5] sentence count
# [6] reading time

s = text_stats("Hello world. Python is fun!")

assert s[2] == 5
assert s[0] == 27
assert s[1] == 23
assert s[4] == "world."
assert s[5] == 2

assert text_stats("") is None
assert text_stats("   ") is None

assert text_stats("one")[3] == 3.0

print("checks passed.")