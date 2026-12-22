# Day 10: Loops

import json

from data.countries import countries


with open("data/countries_data.json", "r") as file:
    countries_data = json.load(file)


# Level 1

# 1. Count From 0 to 10 Using For and While Loops
for i in range(11):
    print(i)

print()

i = 0
while i <= 10:
    print(i)
    i += 1

print()

# 2. Count From 10 to 0 Using For and While Loops
for i in range(10, -1, -1):
    print(i)

print()

i = 10
while i >= 0:
    print(i)
    i -= 1

print()

# 3. Increasing Triangle Pattern
for i in range(1, 8):
    print("#" * i)

print()

# 4. Square Pattern
for row in range(8):
    for column in range(8):
        print("#", end=" ")
    print()

print()

# 5. Multiplication Pattern
for i in range(11):
    print(f"{i} x {i} = {i * i}")

print()

# 6. Iterate Through Skills
skills = ["Python", "Numpy", "Pandas", "Django", "Flask"]

for skill in skills:
    print(skill)

print()

# 7. Even Numbers
for i in range(101):
    if i % 2 == 0:
        print(i)

print()

# 8. Odd Numbers
for i in range(101):
    if i % 2 == 1:
        print(i)

print()


# Level 2

# 1. Sum of Numbers From 0 to 100
total = 0

for i in range(101):
    total += i

print(f"The sum of all numbers is {total}.")

# 2. Sum of Even and Odd Numbers
sum_evens = 0
sum_odds = 0

for i in range(101):
    if i % 2 == 0:
        sum_evens += i
    else:
        sum_odds += i

print(f"The sum of all evens is {sum_evens}. And the sum of all odds is {sum_odds}.\n")


# Level 3

# 1. Countries Containing "land"
for country in countries:
    if "land" in country.lower():
        print(country)
print()

# 2. Reverse Fruit List Using a Loop
fruits = ["banana", "orange", "mango", "lemon"]

left = 0
right = len(fruits) - 1

while left < right:
    fruits[left], fruits[right] = fruits[right], fruits[left]
    left += 1
    right -= 1

print("Reversed fruits:", fruits, "\n")

# 3a. Total Number of Unique Languages
languages = set()

for country in countries_data:
    for language in country["languages"]:
        languages.add(language)

print("Total number of unique languages:", len(languages), "\n")

# 3b. Ten Most Spoken Languages
language_counts = {}

for country in countries_data:
    for language in country["languages"]:
        if language in language_counts:
            language_counts[language] += 1
        else:
            language_counts[language] = 1

top_10_languages = sorted(language_counts.items(), key=lambda item: item[1], reverse=True)[:10]

print("Ten most spoken languages:")
for language, count in top_10_languages:
    print(f"{language}: {count}")
print()

# 3c. Ten Most Populated Countries
top_10_populated = sorted(countries_data, key=lambda country: country["population"], reverse=True)[:10]

print("Ten most populated countries:")
for country in top_10_populated:
    print(f"{country['name']}: {country['population']}")