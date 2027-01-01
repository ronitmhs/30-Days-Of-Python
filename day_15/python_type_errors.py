# Day 15: Python Error Types


# 1. SyntaxError
try:
    exec("print(")
except SyntaxError as e:
    print(f"SyntaxError: {e}")

# 2. NameError
try:
    print(age)
except NameError as e:
    print(f"NameError: {e}")

# 3. IndexError
numbers = [1, 2, 3, 4, 5]

try:
    print(numbers[9])
except IndexError as e:
    print(f"IndexError: {e}")

# 4. ModuleNotFoundError
try:
    import maths
except ModuleNotFoundError as e:
    print(f"ModuleNotFoundError: {e}")

# 5. AttributeError
import math

try:
    print(math.PI)
except AttributeError as e:
    print(f"AttributeError: {e}")

# 6. KeyError
user = {"name": "Asab", "age": 250, "country": "Finland"}

try:
    print(user["county"])
except KeyError as e:
    print(f"KeyError: {e}")

# 7. TypeError
try:
    print(4 + "3")
except TypeError as e:
    print(f"TypeError: {e}")

# 8. ImportError
try:
    from math import power
except ImportError as e:
    print(f"ImportError: {e}")

# 9. ValueError
try:
    print(int("12a"))
except ValueError as e:
    print(f"ValueError: {e}")

# 10. ZeroDivisionError
try:
    print(1 / 0)
except ZeroDivisionError as e:
    print(f"ZeroDivisionError: {e}")