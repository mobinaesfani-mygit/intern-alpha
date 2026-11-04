SPECIAL_CHARS = "!@#$%^&*"


def is_long_enough(pw: str) -> bool:
    count = 0

    for char in pw:
        count += 1

    return count >= 10


def has_upper(pw: str) -> bool:
    for char in pw:
        if "A" <= char <= "Z":
            return True

    return False


def has_lower(pw: str) -> bool:
    for char in pw:
        if "a" <= char <= "z":
            return True

    return False


def has_digit(pw: str) -> bool:
    for char in pw:
        if "0" <= char <= "9":
            return True

    return False


def has_special(pw: str) -> bool:
    for char in pw:
        if char in SPECIAL_CHARS:
            return True

    return False


def has_space(pw: str) -> bool:
    for char in pw:
        if char.isspace():
            return True

    return False


def contains_password(pw: str) -> bool:
    word = "password"

    for i in range(len(pw) - len(word) + 1):
        match = True

        for j in range(len(word)):
            if pw[i + j].lower() != word[j]:
                match = False
                break

        if match:
            return True

    return False


def check_password(pw: str) -> str:
    problems = []

    if not is_long_enough(pw):
        problems.append("too short")

    if not has_upper(pw):
        problems.append("no uppercase")

    if not has_lower(pw):
        problems.append("no lowercase")

    if not has_digit(pw):
        problems.append("no digit")

    if not has_special(pw):
        problems.append("no special character")

    if has_space(pw):
        problems.append("contains a space")

    if contains_password(pw):
        problems.append("contains the word password")

    if len(problems) == 0:
        return "strong"

    return "; ".join(problems)




assert check_password("Abc!2") == "too short"

assert check_password("tehran rain") == (
    "no uppercase; no digit; no special character; contains a space"
)

assert check_password("MyPassword!2026") == (
    "contains the word password"
)

assert check_password("Tehran#Rain2026") == "strong"

assert check_password("abc!234567") == "no uppercase"

assert check_password("ABC!234567") == "no lowercase"

assert check_password("Abcdef!ghij") == "no digit"

assert check_password("Abcdef12345") == "no special character"

assert check_password(" ") == (
    "too short; no uppercase; no lowercase; no digit; "
    "no special character; contains a space"
)

assert check_password("") == (
    "too short; no uppercase; no lowercase; no digit; "
    "no special character"
)

print("All tests passed!")