# Chapter 9 — Esoteric Python Oddities

> *Beyond the Basic Stuff with Python — Al Sweigart*

## 1. Integer Object Reuse (Why 256 Is 256 but 257 Is Not 257)

- `==` compares **values**.
- `is` compares **object identity** (whether two references point to the same object).
- CPython preallocates integer objects from `-5` to `256` as an optimization.
- Multiple variables referencing the same preallocated integer may share one object.

```python
a = 256
b = 256
a is b  # True

c = 257
d = 257
c is d  # False (in the example)
```

- CPython may also reuse identical integer literals within the same statement.

```python
257 is 257  # True (both literals are in the same statement)
```
- These behaviors are implementation details, not rules to rely on.

> **Additional Note:** The `c is d` result above is what an interactive session shows, where each statement is compiled separately. In a script file, the compiler can reuse identical constants within the same code block, so `c = 257` and `d = 257` may make `c is d` print `True`. Python 3.8 and later also emit a `SyntaxWarning` for `is` with a literal such as `257 is 257`, because it is almost always a mistake.

**Important:** Use `==` to compare values. Do not use `is` to compare integers or other simple data types.

---

## 2. String Interning

- CPython may reuse the same string object for identical string literals.
- This optimization is called **string interning**.
- It avoids creating duplicate string objects and can save memory.

```python
spam = 'cat'
eggs = 'cat'

spam is eggs  # True (in the example)
```

- Constructing an identical string dynamically may create a separate object:

```python
spam = 'cat'

bacon = 'c'
bacon += 'at'

spam is bacon  # False (in the example)
```

**Important:**
- String interning is an implementation detail and may not apply to every identical string.
- Never write code that depends on two strings sharing the same identity.
- Use `==` for string value comparisons.

---

## 3. Python's Fake Increment and Decrement Operators

Python does not have `++` or `--` increment/decrement operators.

Use augmented assignment instead:

```python
spam += 1  # Increment by 1
spam -= 1  # Decrement by 1
```

The expressions `++spam` and `--spam` do not increment or decrement a variable in Python.

- `+` and `-` are unary operators when placed before a value.
- Unary `-` negates a number.
- Unary `+` leaves the number's sign unchanged.

```python
spam = 42

-spam    # -42
--spam   # 42
+spam    # 42
```

- `spam++` and `spam--` produce `SyntaxError`.
- The unary `+` operator also exists to complement `-` when overloading operators in custom classes.

---

## 4. `all()` and Empty Sequences

- `all(iterable)` returns `True` when every item in the iterable is truthy.
- It returns `False` when at least one item is falsey.
- It can be combined with list comprehensions to test multiple conditions.

```python
numbers = [43, 44, 45, 46]

all([number > 42 for number in numbers])  # True
```

**Important edge case:**

```python
all([])  # True
```

- An empty iterable contains no falsey items.
- Therefore, `all()` returns `True` for an empty iterable.
- This does not mean that every possible condition is satisfied by an actual item; there are no items to evaluate.

The same happens with a list comprehension over an empty list, even when the conditions contradict each other:

```python
numbers = []

all([n > 42 for n in numbers])   # True
all([n < 42 for n in numbers])   # True
all([n == 42 for n in numbers])  # True
```

No item fails any of the conditions, because there are no items.

---

## 5. Boolean Values Are Integer Values

- In Python, `bool` is a subclass of `int`.
- `True` behaves like `1`, and `False` behaves like `0`.
- Boolean values can be converted to integers using `int()`.

```python
int(True)   # 1
int(False)  # 0

True == 1   # True
False == 0  # True

isinstance(True, bool)  # True
isinstance(True, int)   # True
```

Because of this relationship, Boolean values can participate in arithmetic and operations that accept integers.

```python
True + False + True  # 2
42 * True            # 42
```

They can also be used in sequence indexing because Boolean values behave like integers.

```python
"hello"[False]  # 'h' (False is 0)
"hello"[True]   # 'e' (True is 1)
"hello"[-True]  # 'o' (-True is -1)
```

**Important:**
- This behavior can produce confusing and unreadable code.
- Just because Python allows Boolean values to be used as integers does not mean you should do so in normal application code.
- `bool` was made a subclass of `int` partly to simplify its implementation.
- Python 3 treats `True` and `False` as keywords, so they cannot be reassigned as variable names.

---

## 6. Chaining Multiple Kinds of Operators

Chaining different operators in one expression can produce unexpected results.

Consider:

```python
False == False in [False]
```

The expression evaluates to `True`.

It is equivalent to:

```python
(False == False) and (False in [False])
```

It is **not** equivalent to either of these:

```python
(False == False) in [False]  # False
False == (False in [False])  # False
```

Python supports comparison chaining, just as in:

```python
42 < spam < 99
```

Which is equivalent to:

```python
(42 < spam) and (spam < 99)
```

**Important:** Be careful when mixing comparison operators and membership operators in the same expression. Use parentheses when they make the intended logic clearer.

---

## 7. Python's Antigravity Feature

Python includes a humorous Easter egg:

```python
import antigravity
```

- Importing `antigravity` opens a web browser to a classic XKCD comic about Python.
- This feature uses Python's built-in `webbrowser` module.

You can open a URL yourself using:

```python
import webbrowser

webbrowser.open('https://xkcd.com/353/')
```

- `webbrowser.open()` opens a URL using the operating system's default browser.
- The module can be useful when an application needs to direct users to online information.

---

## Key Takeaways

- `==` compares values; `is` compares object identity.
- CPython may reuse small integer objects and identical string literals as optimizations.
- Never depend on object-reuse behavior in application code.
- Python uses `+= 1` and `-= 1`, not increment/decrement operators.
- `all([])` returns `True` because an empty iterable contains no falsey items.
- `bool` is a subclass of `int`, so `True` and `False` behave like `1` and `0`.
- Chained comparisons can have surprising behavior when different operators are combined.
- `antigravity` is an Easter egg, while `webbrowser.open()` is the practical browser-opening functionality.

**Main Lesson:** Understanding Python's unusual behaviors helps explain surprising results and makes debugging easier. However, unusual language features and implementation details should not be used when they make code less readable or reliable.
