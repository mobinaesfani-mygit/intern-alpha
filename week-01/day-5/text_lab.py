# TASK 01.5.C : this program take a sentence then return information ( i used method string)

sentence = input("Sentence: ")
clean = sentence.strip()
words = clean.split()


print(f"chars (with spaces): {len(clean)}")

no_spaces = "".join(clean.split())
print(f"chars (no spaces): {len(no_spaces)}")


print(f"words: {len(words)}")


print(f"upper: {clean.upper()}")


print(f"reversed: {clean[::-1]}")


print(f"count of 'a': {clean.lower().count('a')}")


slug = "_".join(clean.lower().split())
print(f"slug: {slug}")


print(f"first / last word: {words[0]} / {words[-1]}")


print(f"mentions python: {'python' in clean.lower()}")