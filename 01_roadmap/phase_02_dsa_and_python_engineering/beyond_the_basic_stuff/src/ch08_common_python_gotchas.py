"""
Chapter 8: Common Python Gotchas
Book: Beyond the Basic Stuff with Python
Author: Al Sweigart

Story:
A developer is preparing a small store's inventory data.
During the task, several common Python gotchas appear.
Each section demonstrates the problem and a safer approach.
"""

import copy
import sys
from decimal import Decimal, getcontext


def prepare_inventory():
    """Prepare inventory data without modifying a list while iterating."""

    print("\n1. Modifying a List While Iterating")

    clothes = ["shirt", "red sock", "jacket", "blue sock"]

    # Risky: adding items to the list being iterated over
    # can make the loop process newly added items.
    #
    # for item in clothes:
    #     if "sock" in item:
    #         clothes.append(item)

    # Safer: iterate over a copy of the original list.
    for item in clothes.copy():
        if "sock" in item:
            clothes.append(item)

    print("Paired clothes:", clothes)

    # Another safe approach is to build a new list.
    products = ["laptop", "phone", "broken laptop", "tablet"]

    available_products = [product for product in products if "broken" not in product]

    print("Available products:", available_products)


def understand_references():
    """Understand how assignment and copying affect mutable objects."""

    print("\n2. References and Mutable Objects")

    original_products = ["laptop", "phone", "tablet"]

    # Assignment copies the reference, not the object.
    copied_products = original_products

    original_products[0] = "desktop"

    print("Original:", original_products)
    print("Assigned reference:", copied_products)
    print("Same object:", original_products is copied_products)

    # A shallow copy creates a new outer list.
    shallow_products = copy.copy(original_products)

    shallow_products[0] = "printer"

    print("Original after shallow copy change:", original_products)
    print("Shallow copy:", shallow_products)

    # However, nested mutable objects are still shared.
    nested_products = [["laptop", "phone"], ["tablet"]]

    shallow_nested = copy.copy(nested_products)
    shallow_nested[0][0] = "desktop"

    print("Original nested list:", nested_products)
    print("Shallow nested copy:", shallow_nested)

    # A deep copy also copies nested objects.
    deep_nested = copy.deepcopy(nested_products)
    deep_nested[0][0] = "camera"

    print("Original after deep copy change:", nested_products)
    print("Deep copy:", deep_nested)

    # A list stores references to its items, not the items themselves.
    # sys.getsizeof() reports the size of the object itself,
    # not the size of the objects it refers to.
    short_text = "cat"
    long_text = "cat" * 1000

    short_list = [short_text]
    long_list = [long_text]

    print("Size of short string:", sys.getsizeof(short_text))
    print("Size of long string:", sys.getsizeof(long_text))
    print("Size of list holding the short string:", sys.getsizeof(short_list))
    print("Size of list holding the long string:", sys.getsizeof(long_list))
    print("Same list size:", sys.getsizeof(short_list) == sys.getsizeof(long_list))


def create_orders(customer, items=None):
    """Create an order without sharing a mutable default argument."""

    # Using a mutable default such as items=[] is dangerous.
    # Default values are created once when the def statement runs,
    # not every time the function is called.

    if items is None:
        items = []

    items.append(customer)

    return items


def demonstrate_default_arguments():
    """Show that each call gets its own list when the default is None."""

    print("\n3. Mutable Default Arguments")

    # Problem (commented out so it does not affect the demo):
    # a mutable default is created once and shared by every call.
    #
    # def create_orders_bad(customer, items=[]):
    #     items.append(customer)
    #     return items
    #
    # first_order = create_orders_bad("Customer A")
    # second_order = create_orders_bad("Customer B")
    #
    # print(first_order)   # ['Customer A', 'Customer B']
    # print(second_order)  # ['Customer A', 'Customer B']
    # print(first_order is second_order)  # True
    #
    # Safe version: items=None, as in create_orders() above.

    first_order = create_orders("Customer A")
    second_order = create_orders("Customer B")

    print("First order:", first_order)
    print("Second order:", second_order)


def build_report():
    """Build a report without repeated string concatenation."""

    print("\n4. Building Strings Efficiently")

    products = ["Laptop", "Phone", "Tablet"]

    # Repeated concatenation creates new string objects.
    # This can become inefficient inside large loops.
    #
    # report = ""
    # for product in products:
    #     report += product + "\n"

    # Better: collect smaller strings and join them once.
    report_parts = []

    for product in products:
        report_parts.append(product)

    report = "\n".join(report_parts)

    print("Inventory report:")
    print(report)

    # For a small number of concatenations,
    # ordinary concatenation and f-strings are perfectly fine.


def sort_product_names():
    """Sort product names while accounting for character code points."""

    print("\n5. Sorting Is Not Always Alphabetical")

    products = ["zebra", "Apple", "banana", "Zebra"]

    products.sort()
    print("Default sorting:", products)

    # sort() uses character code-point ordering.
    # Uppercase and lowercase letters have different code points.
    # key=str.lower provides case-insensitive sorting; it is not a
    # guarantee of correct alphabetical order for every language.
    products.sort(key=str.lower)

    print("Case-insensitive sorting:", products)

    print("Code point of A:", ord("A"))
    print("Code point of a:", ord("a"))
    print("Character for code point 97:", chr(97))


def calculate_prices():
    """Demonstrate floating-point rounding errors and Decimal."""

    print("\n6. Floating-Point Rounding Errors")

    price = 0.1 + 0.1 + 0.1

    print("Float result:", price)
    print("Float comparison:", price == 0.3)

    # Binary floating-point cannot represent some decimal
    # fractions exactly.

    # Decimal is useful when exact decimal arithmetic is required.
    # Pass strings to Decimal to avoid inheriting float imprecision.
    exact_price = Decimal("0.1") + Decimal("0.1") + Decimal("0.1")

    print("Decimal result:", exact_price)
    print("Decimal comparison:", exact_price == Decimal("0.3"))

    # Decimal does not have unlimited precision either.
    # The default precision is 28 significant digits.
    print("Default Decimal precision:", getcontext().prec)

    third = Decimal(1) / 3

    print("One third:", third)
    print("Third times 3 equals one:", third * 3 == 1)


def compare_products():
    """Avoid misleading chained inequality comparisons."""

    print("\n7. Chaining Inequality Operators")

    first_product = "laptop"
    second_product = "phone"
    third_product = "laptop"

    # This does NOT check that all three values are different.
    result = first_product != second_product != third_product

    print("Chained inequality result:", result)

    # Python evaluates the expression as:
    # (first_product != second_product)
    # and (second_product != third_product)

    # To check that all three values are different:
    all_different = (
        first_product != second_product
        and first_product != third_product
        and second_product != third_product
    )

    print("All products are different:", all_different)


def create_product_record():
    """Create a tuple containing a single product name."""

    print("\n8. Single-Item Tuples")

    # Parentheses alone do not create a tuple: this is just a string.
    product_name = "Laptop"

    print("Without comma:", type(product_name))
    print("First character:", product_name[0])

    # The comma makes it a single-item tuple.
    product_record = ("Laptop",)

    print("With comma:", type(product_record))
    print("Product name:", product_record[0])


def main():
    print("STORE INVENTORY - PYTHON GOTCHAS")

    prepare_inventory()
    understand_references()
    demonstrate_default_arguments()
    build_report()
    sort_product_names()
    calculate_prices()
    compare_products()
    create_product_record()

    print("\nInventory preparation completed.")


if __name__ == "__main__":
    main()
