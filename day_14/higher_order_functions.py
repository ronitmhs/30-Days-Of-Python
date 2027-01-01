# Day 14: Higher Order Functions

from functools import reduce
import json
from data.countries import countries as countries_level_2

with open("data/countries_data.json", "r") as file:
    countries_data = json.load(file)
    
    
countries = ['Estonia', 'Finland', 'Sweden', 'Denmark', 'Norway', 'Iceland']
names = ['Asabeneh', 'Lidiya', 'Ermias', 'Abraham']
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]


# Level 1

# 1. Map, Filter, and Reduce
print("map() transforms each element from an iterable")
print("filter() keeps only the items that satisfy a condition")
print("reduce() repeatedly combines items into a single value\n")

# 2. Higher Order Functions, Closures, and Decorators
print("A higher order function takes a function as an argument or returns a function")
print("A closure is a nested function that remembers variables from its enclosing scope")
print("A decorator is a function that modifies or extends another function\n")

# 3. Functions as Arguments
# A function can be stored in a variable and passed to another function.
# Example:
def squared(num):
    return num ** 2

print(f"The square of each number in the list is {list(map(squared, numbers))}.\n")

# 4. Iterate Through Countries
for country in countries:
    print(country)
print()

# 5. Iterate Through Names
for name in names:
    print(name)
print()

# 6. Iterate Through Numbers
for number in numbers:
    print(number)
print()


# Level 2

# 1. Convert Countries to Uppercase
print(list(map(lambda x: x.upper(), countries)))

# 2. Square Numbers
print(list(map(lambda x: x ** 2, numbers)))

# 3. Convert Names to Uppercase
print(list(map(lambda x: x.upper(), names)))

# 4. Filter Out Countries Containing "land"
print(list(filter(lambda x: "land" not in x, countries)))

# 5. Filter Out Countries With Exactly Six Characters
print(list(filter(lambda x: len(x) != 6, countries)))

# 6. Filter Out Countries With Six or More Characters
print(list(filter(lambda x: len(x) < 6, countries)))

# 7. Filter Out Countries Starting With "E"
print(list(filter(lambda x: x[0] != 'E', countries)))

# 8. Chain Map and Filter
print(list(map(lambda x: x.upper(), list(filter(lambda x: len(x) != 6, countries)))))

# 9. Get String Items
def get_string_lists(lst):
    return list(filter(lambda x: isinstance(x, str), lst))

# 10. Sum Numbers With Reduce
print(reduce(lambda x, y: x + y, numbers))

# 11. Concatenate Countries With Reduce
print(reduce(lambda current, next: f"{current}, {next}" if next != countries[-1] else f"{current}, and {next} are north European countries", countries))

# 12. Categorize Countries
def categorize_countries(pattern):
    return [country for country in countries_level_2 if pattern.lower() in country.lower()]

# 13. Count Countries by Starting Letter
def count_countries_by_letter():
    count = {}

    for country in countries_level_2:
        first_letter = country[0].upper()

        if first_letter in count:
            count[first_letter] += 1
        else:
            count[first_letter] = 1

    return count

# 14. Get First Ten Countries
def get_first_ten_countries():
    return countries_level_2[:10]

# 15. Get Last Ten Countries
def get_last_ten_countries():
    return countries_level_2[-10:]


# Level 3

# 1a. Sort Countries by Name, Capital, and Population
sorted_by_name = sorted(countries_data, key=lambda x: x["name"])
sorted_by_capital = sorted(countries_data, key=lambda x: x["capital"])
sorted_by_population = sorted(countries_data, key=lambda x: x["population"], reverse=True)

# 1b. Find Ten Most Spoken Languages
language_counts = {}

for country in countries_data:
    for language in country["languages"]:
        if language in language_counts:
            language_counts[language] += 1
        else:
            language_counts[language] = 1

top_10_languages = sorted(language_counts.items(), key=lambda item: item[1], reverse=True)[:10]

# 1c. Find Ten Most Populated Countries
top_10_populated = sorted(countries_data, key=lambda x: x["population"], reverse=True)[:10]