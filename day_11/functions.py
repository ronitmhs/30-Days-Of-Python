# Day 11: Functions

import math
import cmath
import keyword
import json

with open("data/countries_data.json", "r") as file:
    countries_data = json.load(file)


# Level 1

# 1. Add Two Numbers
def add_two_numbers(a, b):
    return a + b

# 2. Calculate Circle Area
def area_of_circle(r):
    return math.pi * r ** 2

# 3. Add Arbitrary Numbers
def add_all_nums(*args):
    total = 0
    
    for num in args:
        if not isinstance(num, (int, float)):
            raise TypeError("All arguments must be numbers.")
        total += num
        
    return total

# 4. Convert Celsius to Fahrenheit
def convert_celsius_to_fahrenheit(c):
    f = (c * 9 / 5) + 32
    return f

# 5. Determine Season
def check_season(month):
    month = month.lower()
    if month in ("september", "october", "november"):
        return "Autumn"
    elif month in ("december", "january", "february"):
        return "Winter"
    elif month in ("march", "april", "may"):
        return "Spring"
    elif month in ("june", "july", "august"):
        return "Summer"
    else:
        raise ValueError("Invalid month.")

# 6. Calculate Slope
def calculate_slope(x1, y1, x2, y2):
    if not all(isinstance(value, (int, float)) for value in (x1, y1, x2, y2)):
        raise TypeError("All coordinates must be numbers.")

    slope = (y2 - y1) / (x2 - x1)
    return slope

# 7. Solve Quadratic Equation
def solve_quadratic_eqn(a, b, c):
    if a == 0:
        raise ValueError("Coefficient 'a' cannot be zero.")
    
    discriminant = cmath.sqrt(b ** 2 - 4 * a * c)
    x1 = (-b + discriminant) / (2 * a)
    x2 = (-b - discriminant) / (2 * a)

    # Convert Real Roots From Complex to Float
    if x1.imag == 0:
        x1 = x1.real
    if x2.imag == 0:
        x2 = x2.real

    if x1 == x2:
        return x1
    else:
        return x1, x2

# 8. Print List Items
def print_list(lst):
    if not isinstance(lst, list):
        raise TypeError("Argument must be a list.")

    for item in lst:
        print(item)

# 9. Reverse List
def reverse_list(arr):
    reversed_arr = []
    
    for i in range(len(arr) - 1, -1, -1):
        reversed_arr.append(arr[i])
    
    return reversed_arr

# 10. Capitalize List Items
def capitalize_list_items(lst):
    if not isinstance(lst, list):
        raise TypeError("Argument must be a list.")

    res = []
    for item in lst:
        res.append(item.capitalize())
    
    return res

# 11. Add Item to List
def add_item(lst, item):
    lst_add = lst.copy()
    lst_add.append(item)
    return lst_add

# 12. Remove Item From List
def remove_item(lst, item):
    lst_remove = lst.copy()
    lst_remove.remove(item)
    return lst_remove

# 13. Sum Numbers in Range
def sum_of_numbers(n):
    total = 0

    for i in range(n + 1):
        total += i

    return total
        
# 14. Sum Odd Numbers
def sum_of_odds(n):
    total = 0
    
    for i in range(n + 1):
        if i % 2 == 1:
            total += i
        
    return total

# 15. Sum Even Numbers
def sum_of_even(n):
    total = 0
    
    for i in range(n + 1):
        if i % 2 == 0:
            total += i
        
    return total


# Level 2

# 1. Count Even and Odd Numbers
def evens_and_odds(num):
    evens = odds = 0

    for i in range(num + 1):
        if i % 2 == 0:
            evens += 1
        else:
            odds += 1

    return f"The number of odds are {odds}.\nThe number of evens are {evens}."
    
# 2. Calculate Factorial
def factorial(n):
    fac = 1
    for num in range(2, n + 1):
        fac *= num
    return fac

# 3. Check if Empty
def is_empty(value):
    if not value:
        return "Empty"
    else:
        return "Not Empty"

# 4a. Calculate Mean
def calculate_mean(lst):
    return sum(lst) / len(lst)

# 4b. Calculate Median
def calculate_median(lst):
    lst = sorted(lst)
    middle = len(lst) // 2

    if len(lst) % 2 == 0:
        return (lst[middle - 1] + lst[middle]) / 2

    return lst[middle]

# 4c. Calculate Mode
def calculate_mode(lst):
    counts = {}

    for num in lst:
        if num in counts:
            counts[num] += 1
        else:
            counts[num] = 1

    highest_count = max(counts.values())
    for num, count in counts.items():
        if count == highest_count:
            return num

# 4d. Calculate Range
def calculate_range(lst):
    return max(lst) - min(lst)

# 4e. Calculate Variance
def calculate_variance(lst):
    mean = calculate_mean(lst)
    total = 0

    for x in lst:
        total += (x - mean) ** 2

    return total / len(lst)

# 4f. Calculate Standard Deviation
def calculate_std(lst):
    return calculate_variance(lst) ** 0.5

# 5. Greet With Default Name
def greet(name="Guest"):
    return f"Hello, {name}!"

# 6. Show Named Arguments
def show_args(**args):
    result = "Received: "
    
    for k, v in args.items():
        result += f"{k}: {v}, "

    return result.rstrip(", ")


# Level 3

# 1. Check Prime Number
def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, math.isqrt(n) + 1):
        if n % i == 0:
            return False
        
    return True
        
# 2. Check Unique List Items
def all_unique(items):
    return len(items) == len(set(items))

# 3. Check Same Data Type
def all_same_type(items):
    if not items:
        return True

    first_type = type(items[0])
    return all(type(item) is first_type for item in items)

# 4. Check Valid Python Variable
def is_valid_variable(variable):
    return variable.isidentifier() and not keyword.iskeyword(variable)

# 5a. Find Most Spoken Languages
def most_spoken_languages(n=10):
    language_counts = {}

    for country in countries_data:
        for language in country["languages"]:
            if language in language_counts:
                language_counts[language] += 1
            else:
                language_counts[language] = 1

    return sorted(language_counts.items(), key=lambda item: item[1], reverse=True)[:n]

# 5b. Find Most Populated Countries
def most_populated_countries(n=10):
    return sorted(countries_data, key=lambda country: country["population"], reverse=True)[:n]