# Chapter 9 — Esoteric Python Oddities
# Code-Driven Story

"""
A small Python investigation into some unusual language behaviors.

The story follows a developer who encounters unexpected results
while experimenting with Python objects, operators, and built-in functions.
"""


# ============================================================
# 1. Why 256 Is 256 but 257 Is Not 257
# ============================================================

print("\n--- 1. Integer Object Reuse ---")

# == compares values.
# is compares object identity.

a = 256
b = 256

print(a == b)  # True: same value
print(a is b)  # True in CPython: reused integer object

c = 257
d = 257

print(c == d)  # True: same value
print(c is d)  # Depends on where the code runs (see below)

# This is an implementation detail, not a guarantee. In an interactive
# session it usually prints False, because each statement is compiled
# separately. In a script file like this one, the compiler can reuse
# identical constants within the same code block, so it may print True.

# Integers created at runtime are separate objects outside -5..256:

e = int("257")
f = int("257")

print(e == f)  # True: same value
print(e is f)  # False in CPython: two separate objects

# CPython preallocates integers from -5 to 256.
# This is an implementation detail, not a behavior to rely on.

# CPython may also reuse identical integer literals
# within the same statement.

print(257 is 257)  # True in CPython: both literals are in the same statement  # noqa

# Python 3.8 and later print a SyntaxWarning for the line above when
# this file runs. That is expected: `is` with a literal is almost
# always a mistake.
#
# The `# noqa` comment does not prevent it: noqa only silences linters
# such as Flake8, not the Python interpreter. The warning is part of
# the lesson.

# Never use `is` to compare integer values.
# Use `==` instead.


# ============================================================
# 2. String Interning
# ============================================================

print("\n--- 2. String Interning ---")

spam = "cat"
eggs = "cat"

print(spam == eggs)  # True: same value
print(spam is eggs)  # True in this example

# CPython may reuse the same object for identical string literals.
# This optimization is called string interning.

# Building the same string dynamically may create another object.

bacon = "c"
bacon += "at"

print(spam == bacon)  # True: same value
print(spam is bacon)  # False in this example

# String interning is an implementation detail.
# Never depend on string identity when comparing string values.


# ============================================================
# 3. Python's Fake Increment and Decrement Operators
# ============================================================

print("\n--- 3. Fake Increment and Decrement ---")

number = 42

# Python does not have ++ or -- increment/decrement operators.

number += 1
print(number)  # 43

number -= 1
print(number)  # 42

# The unary minus operator changes the sign.

print(-number)  # -42
print(-(-number))  # 42

# The unary plus operator leaves the value unchanged.

print(+number)  # 42

# Unary plus also exists to support operator overloading in custom
# classes, where it complements unary minus.

# These expressions do not increment or decrement:
# ++number is equivalent to +(+number)
# --number is equivalent to -(-number)

# The postfix forms are invalid Python syntax:
# number++
# number--

# Use += 1 and -= 1 for incrementing and decrementing.


# ============================================================
# 4. All of Nothing
# ============================================================

print("\n--- 4. The all() Function ---")

numbers = [67, 39, 20, 55, 13, 45, 44]

# Check whether every number is greater than 42.

conditions = [number > 42 for number in numbers]

print(conditions)
# [True, False, False, True, False, True, True]

print(all(conditions))  # False

# Every item must be truthy for all() to return True.

more_numbers = [43, 44, 45, 46]

print(all(number > 42 for number in more_numbers))  # True

# An empty iterable is a special case.

empty_list = []

print(all(empty_list))  # True

# Why?
# There is no falsey item in the empty iterable.
# Therefore, the condition "there are no falsey items" is True.

# This does NOT mean that an empty list contains items
# satisfying every possible condition.

# The same happens with conditions that contradict each other:

print(all([n > 42 for n in empty_list]))  # True
print(all([n < 42 for n in empty_list]))  # True
print(all([n == 42 for n in empty_list]))  # True

# No item fails any of these conditions, because there are no items.


# ============================================================
# 5. Boolean Values Are Integer Values
# ============================================================

print("\n--- 5. Booleans and Integers ---")

print(int(True))  # 1
print(int(False))  # 0

print(True == 1)  # True
print(False == 0)  # True

# bool is a subclass of int.

print(isinstance(True, bool))  # True
print(isinstance(True, int))  # True

# Boolean values can participate in arithmetic.

print(True + False + True + True)  # 3
print(42 * True)  # 42
print(-True)  # -1

# They can also be used as sequence indexes.

word = "hello"

print(word[False])  # h: same as word[0]
print(word[True])  # e: same as word[1]
print(word[-True])  # o: same as word[-1]

# Python allows these operations, but they are usually
# confusing and should be avoided in real-world code.

# In Python 3, True and False are keywords and cannot
# be reassigned as variable names.


# ============================================================
# 6. Chaining Multiple Kinds of Operators
# ============================================================

print("\n--- 6. Chained Comparisons ---")

result = False == False in [False]  # noqa

print(result)  # True

# This is equivalent to:

result = (False == False) and (False in [False])  # noqa

print(result)  # True

# It is NOT equivalent to either of these:

print((False == False) in [False])  # False  # noqa
print(False == (False in [False]))  # False  # noqa

# Python supports comparison chaining.

number = 50

print(42 < number < 99)  # True

# Equivalent to:

print((42 < number) and (number < 99))  # True

# Mixing different operators can make expressions difficult
# to understand. Use parentheses when they improve clarity.


# ============================================================
# 7. Python's Antigravity Feature
# ============================================================

print("\n--- 7. Antigravity and the Web Browser ---")

# Python has a humorous Easter egg.

# Uncomment the following line to open the XKCD comic
# associated with Python's antigravity feature:

# import antigravity

# The antigravity module opens a browser to a classic XKCD comic.

# The practical functionality comes from the webbrowser module.


# Uncomment both lines to open the same comic directly:

# import webbrowser
# webbrowser.open("https://xkcd.com/353/")

# webbrowser.open() opens a URL using the system's default browser.


# ============================================================
# Final Lessons
# ============================================================

print("\n--- Final Lessons ---")

"""
1. Use == to compare values and is to compare object identity.
2. Integer reuse and string interning are CPython optimizations.
3. Python uses += 1 and -= 1 instead of increment/decrement operators.
4. all([]) returns True because an empty iterable has no falsey items.
5. bool is a subclass of int, but using booleans as numbers can hurt readability.
6. Chained comparisons can produce surprising results when operators are mixed.
7. The antigravity module is an Easter egg; webbrowser provides practical
   browser-opening functionality.

Main lesson:
Understanding unusual Python behavior helps explain unexpected results
and makes debugging easier. However, production code should favor
clarity and predictable behavior over clever tricks.
"""
