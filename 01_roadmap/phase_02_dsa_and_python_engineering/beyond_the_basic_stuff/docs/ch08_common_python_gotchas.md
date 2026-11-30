# Chapter 8: Common Python Gotchas

> *Beyond the Basic Stuff with Python — Al Sweigart*

## 1. Don't Add or Delete Items from a List While Looping Over It

Changing the number of items in a list while iterating over it can cause unexpected behavior.

### Adding items
- Appending items to the list being iterated over can make the loop process the newly added items.
- If each new item causes another item to be appended, the loop may never end.

### Deleting items
- Deleting an item shifts the remaining items to lower indexes.
- The loop may skip an item because its index has changed.

### Safer approaches

**Create a separate list:**
- Build a new list containing the items you want.
- After the loop, use the new list to replace or extend the original list.

**Use a list comprehension:**
```python
greetings = ['hello', 'hello', 'mello', 'yello', 'hello']
greetings = [word for word in greetings if word == 'hello']
```
- This is shorter and avoids modifying the list during iteration.
- According to the book, it is not necessarily faster or more memory-efficient than the equivalent loop.

**Iterate backward:**
- Iterating from the last index to the first allows safe deletion because the indexes of the items still to be visited do not change.
- You can also append items to the end while iterating backward.
- Repeatedly shifting list elements after deletion can make this approach inefficient for long lists.
- Creating a new list is usually the simplest and safest option, as the book explains.

### Important distinction
- Modifying an existing list item's value is generally safe while iterating.
- The main danger is changing the **number** of items (by adding or removing them) during iteration.

## 2. References, Memory Usage, and `sys.getsizeof()`

Python variables do not contain objects directly; they refer to objects.

- A list stores references to its elements, not the actual objects themselves.
- Appending an existing object to another list copies its reference, not the object.
- This is why creating a new list to avoid modifying a list during iteration is often less expensive than it might seem.

### `sys.getsizeof()`
- Returns the memory size of an object itself, in bytes.
- It does not include the memory occupied by all objects referenced by that object.
- A list containing a short string and a list containing a long string can have the same reported size because the list stores references to those strings.

## 3. Don't Copy Mutable Values Without `copy.copy()` and `copy.deepcopy()`

Assignment statements do not copy objects. They copy references.

```python
spam = [1, 2, 3]
cheese = spam
```

- `spam` and `cheese` refer to the same list object.
- Modifying the list through either variable affects the same object.
- Passing a mutable object to a function also passes its reference; it does not automatically create a copy.

### Shallow copy: `copy.copy()`

```python
import copy

bacon = [2, 4, 8, 16]
ham = copy.copy(bacon)
```

- Creates a new outer list.
- Changes to the outer list in one variable do not affect the other.
- However, if the list contains nested mutable objects, their references are still shared.

### Deep copy: `copy.deepcopy()`

```python
import copy

bacon = [[1, 2], [3, 4]]
ham = copy.deepcopy(bacon)
```

- Creates a new outer list and recursively copies the objects it contains.
- Changes to nested lists in one copy do not affect the other.
- It is generally slower than a shallow copy.

### Shallow vs. deep: nested lists

```python
import copy

original = [[1, 2], [3, 4]]
shallow = copy.copy(original)
deep = copy.deepcopy(original)

original[0].append(99)

print(original)  # [[1, 2, 99], [3, 4]]
print(shallow)   # [[1, 2, 99], [3, 4]]  (the inner list is shared)
print(deep)      # [[1, 2], [3, 4]]      (independent copy)
```

A shallow copy creates a new outer list, but the inner lists remain shared between the original and the copy.

**Key distinction:**

| Operation | What it does |
|---|---|
| Assignment (`=`) | Copies a reference |
| `copy.copy()` | Creates a shallow copy |
| `copy.deepcopy()` | Recursively copies nested objects |

## 4. Don't Use Mutable Values for Default Arguments

Default argument values are created when Python executes the function's `def` statement, not every time the function is called.

Using a mutable object such as a list or dictionary as a default argument can therefore cause multiple function calls to share the same object.

### Problematic example

```python
def add_ingredient(ingredient, sandwich=['bread', 'bread']):
    sandwich.insert(1, ingredient)
    return sandwich
```

- The default list is created once.
- Later calls reuse the same list.
- Changes made by one call can affect subsequent calls.

### Recommended approach: use `None`

```python
def add_ingredient(ingredient, sandwich=None):
    if sandwich is None:
        sandwich = ['bread', 'bread']

    sandwich.insert(1, ingredient)
    return sandwich
```

- `None` is used as the default value.
- A new list is created inside the function whenever no list is supplied.
- Each call receives its own list instead of sharing one default list.

Mutable types mentioned in the chapter include:
- Lists
- Dictionaries
- Sets
- Objects created from classes

**Rule:** Avoid using mutable objects as default argument values.

## 5. Don't Build Strings with Repeated String Concatenation

Strings are immutable:
- A string cannot be modified in place.
- Operations that appear to change a string actually create a new string object.
- This includes concatenation, f-strings, `format()`, and `%` formatting.

Repeated concatenation inside a loop can be inefficient because Python repeatedly creates new intermediate strings.

### Less efficient approach for many iterations

```python
final_string = ''

for i in range(100000):
    final_string += 'spam '
```

### Recommended approach

```python
parts = []

for i in range(100000):
    parts.append('spam ')

final_string = ''.join(parts)
```

- Append smaller strings to a list.
- Use `''.join()` to combine them into one final string.
- This avoids repeatedly creating intermediate concatenated strings.

**Important:** Do not obsessively avoid concatenation. For a small number of operations, the performance difference may be negligible.

## 6. Don't Expect `sort()` to Sort Alphabetically

Python's `list.sort()` sorts strings according to their character code points, not according to ordinary alphabetical order.

For example:

```python
letters = ['z', 'A', 'a', 'Z']
letters.sort()

# ['A', 'Z', 'a', 'z']
```

- Uppercase and lowercase letters have different code points.
- Consequently, uppercase `Z` comes before lowercase `a`.

### Character code points

- `ord(character)` returns the numeric code point of a character.
- `chr(number)` returns the character represented by a code point.

```python
ord('a')  # 97
chr(97)   # 'a'
```

### Case-insensitive sorting

```python
letters.sort(key=str.lower)
```

- The `key` parameter tells `sort()` to compare values as if they had been converted to lowercase.
- The original strings are not actually converted to lowercase.

> **Additional Note:** `key=str.lower` makes the comparison case-insensitive; it is not a guarantee of correct alphabetical order for every language.

**Terminology from the chapter:**
- ASCII maps characters to numeric codes.
- Unicode includes ASCII's code points and many additional characters.
- Python's `sort()` uses code-point ordering by default, not language-aware alphabetical ordering.

The chapter also identifies Timsort as the sorting algorithm used by Python's `sort()` method. It is a hybrid of merge sort and insertion sort.

## 7. Don't Assume Floating-Point Numbers Are Perfectly Accurate

Computers represent numbers internally using binary digits (`0` and `1`).

The IEEE 754 standard defines how floating-point numbers are represented. Some decimal fractions cannot be represented exactly in binary.

For example:

```python
0.1 + 0.1 + 0.1
# 0.30000000000000004

0.3 == (0.1 + 0.1 + 0.1)
# False
```

- These small differences are floating-point rounding errors.
- They are not specific to Python; they result from the IEEE 754 representation used by computer hardware.
- Floating-point values also cannot represent every whole number greater than `2^53` exactly.

### Possible approaches

**Use integers with smaller denominations when appropriate:**
- Store money as cents instead of fractional dollars.
- Store milliseconds instead of fractional seconds.

**Use the `decimal` module when exact decimal precision is needed:**

```python
import decimal

d = decimal.Decimal('0.1')
d + d + d
# Decimal('0.3')
```

Important details:
- Pass a string to `Decimal()` when creating a value from a decimal literal.
- Passing a float directly preserves the float's existing imprecision.

```python
decimal.Decimal(0.1)    # Inherits float imprecision
decimal.Decimal('0.1') # Represents exact decimal 0.1
```

### Decimal limitations

- `Decimal` is slower than `float`, though it represents decimal fractions such as `0.1` exactly.
- `Decimal` does not provide unlimited precision.

For example, `Decimal` still cannot represent one third exactly:

```python
import decimal

d = decimal.Decimal(1) / 3
d
# Decimal('0.3333333333333333333333333333')

d * 3 == 1
# False
```

- Its default precision is 28 significant digits.
- Precision can be inspected and changed through the decimal context.

```python
decimal.getcontext().prec
# 28

decimal.getcontext().prec = 2
decimal.Decimal(1) / 3
# Decimal('0.33')
```

- Do not mix `Decimal` and `float` values directly in arithmetic; Python raises a `TypeError`.

## 8. Don't Chain Inequality `!=` Operators

Python allows chained comparisons, such as:

```python
18 < age < 35
```

This is equivalent to:

```python
18 < age and age < 35
```

However, chaining `!=` does not mean that all compared values must be different from one another.

```python
a = 'cat'
b = 'dog'
c = 'cat'

a != b != c
# True
```

The expression is equivalent to:

```python
(a != b) and (b != c)
```

It does not check whether `a != c`.

**Rule:** Avoid chaining `!=` when you need to verify that several values are all different.

## 9. Don't Forget the Comma in Single-Item Tuples

The comma, not the parentheses, makes a tuple.

```python
value = ('cat')
type(value)  # str

value = ('cat',)
type(value)  # tuple
```

- `('cat')` is simply a string enclosed in parentheses.
- `('cat',)` is a tuple containing one item.
- The trailing comma is required for a single-item tuple.

**Rule:** Always include the comma when creating a tuple with one item.

---

## Chapter Takeaways

1. Avoid adding or deleting list items while iterating over the same list.
2. Understand that assignment copies references, not objects.
3. Know the difference between shallow copies and deep copies.
4. Never use mutable objects as function default arguments; use `None` and create a new object inside the function.
5. Use a list and `join()` when building strings through many repeated additions.
6. Remember that `sort()` uses character code-point order, not ordinary alphabetical order.
7. Understand floating-point rounding errors and use `Decimal` when exact decimal precision is required.
8. Avoid chained `!=` comparisons when checking whether all values are different.
9. Remember the comma in a single-item tuple.

**Central lesson:** Many Python bugs come from misunderstanding object references, mutability, iteration behavior, and the way Python represents and compares values.
