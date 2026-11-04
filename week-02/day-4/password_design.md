# Password Validator — Design

## 1. Understand

### Problem
We need a program that checks if a password is strong or not.
If the password is not strong, the program should explain why.

### Input
- A string containing the password.

### Output
- `"strong"` if all rules are passed.
- A list of problems separated by `;` if the password is invalid.

### Rules

A strong password must:

1. Have at least 10 characters.
2. Contain at least one uppercase letter.
3. Contain at least one lowercase letter.
4. Contain at least one digit.
5. Contain at least one special character from `!@#$%^&*`.
6. Have no spaces.
7. Not contain the word `password`, regardless of uppercase or lowercase letters.

### Expected Examples

| # | Password | Expected Output |
|---|---|---|
| 1 | `Abc!2` | `too short` |
| 2 | `tehran rain` | `no uppercase; no digit; no special character; contains a space` |
| 3 | `MyPassword!2026` | `contains the word password` |
| 4 | `Tehran#Rain2026` | `strong` |
| 5 | `abc!234567` | `no uppercase` |
| 6 | `ABC!234567` | `no lowercase` |
| 7 | `Abcdef!ghij` | `no digit` |
| 8 | `Abcdef12345` | `no special character` |
| 9 | ` ` | `too short; no uppercase; no lowercase; no digit; no special character; contains a space` |
| 10 | `""` | `too short; no uppercase; no lowercase; no digit; no special character`|

## 2. Decomposition

The problem is divided into small helper functions. Each function checks one password rule.

### Flowchart

```mermaid
flowchart TD
    A["Password Validator"] --> B["Check Length"]
    A --> C["Check Uppercase"]
    A --> D["Check Lowercase"]
    A --> E["Check Digit"]
    A --> F["Check Special Character"]
    A --> G["Check Spaces"]
    A --> H["Check Forbidden Word"]

    B --> I["Collect Problems"]
    C --> I
    D --> I
    E --> I
    F --> I
    G --> I
    H --> I

    I --> J{"Any Problems?"}
    J -->|No| K["Return strong"]
    J -->|Yes| L["Return Error List"]
```

### Helper Functions

- `is_long_enough()` checks the password length.
- `has_upper()` checks for an uppercase letter.
- `has_lower()` checks for a lowercase letter.
- `has_digit()` checks for a number.
- `has_special()` checks for a special character.
- `has_space()` checks for whitespace.
- `contains_password()` checks for the word password.
- `check_password()` calls all helper functions and collects the problems.

## 3. Pseudocode

FUNCTION check_password(pw):

    problems = empty list

    IF password is shorter than 10:
        ADD "too short" to problems

    IF password has no uppercase letter:
        ADD "no uppercase" to problems

    IF password has no lowercase letter:
        ADD "no lowercase" to problems

    IF password has no digit:
        ADD "no digit" to problems

    IF password has no special character:
        ADD "no special character" to problems

    IF password contains whitespace:
        ADD "contains a space" to problems

    IF password contains the word "password":
        ADD "contains the word password" to problems

    IF problems is empty:
        RETURN "strong"

    RETURN problems joined with "; "