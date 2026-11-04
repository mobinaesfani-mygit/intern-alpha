# Args Lab — Scope and Arguments


### Code 1 

```bash
x = 5
def f():
    x = 10
    return x

print(f(), x)
```

**My prediction:**

The output : `10 5`.

**Actual output:**

```text
10 5
```

**Explanation:**

The variable `x` inside the function is local. It does not change the global variable `x`.

### Code 2 
```bash
def g(a, b=2, *rest, c, **opts):
    return a, b, rest, c, opts
print(g(1, c=3))
print(g(1, 4, 5, 6, c=7, mode="fast"))
```

**My prediction:**

First call:

```text
(1, 2, (), 3, {})
```

Second call:

```text
(1, 4, (5, 6), 7, {'mode': 'fast'})
```

**Actual output:**

```text
(1, 2, (), 3, {})
(1, 4, (5, 6), 7, {'mode': 'fast'})
```

**Explanation:**

- `a` gets the first argument.
- `b` has a default value of `2`.
- `*rest` collects extra positional arguments into a tuple.
- `c` is keyword-only because it comes after `*rest`.
- `**opts` collects extra keyword arguments into a dictionary.

### Code 3 

```bash
def h(n):
    if n > 0:
        return "positive"
print(h(-1))
```

**My prediction:**

The output : `None`.

**Actual output:**

```text
None
```

**Explanation:**

When the condition is false, the function does not reach a return statement. Python returns `None` automatically.

### Code 4

```bash
def k(*, name):
    return name.title()
print(k("sara"))
```

**My prediction:**

The code raise : `TypeError`.

**Actual result:**

```text
TypeError
```

**Explanation:**

The `*` makes all arguments after it keyword-only. So `name` must be passed using its name.

Correct call:

```python
print(k(name="sara"))
```

Output:

```text
Sara
```

