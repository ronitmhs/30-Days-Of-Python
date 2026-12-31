# Day 13: List Comprehension


# 1. Filter Negative Numbers and Zero
numbers = [-4, -3, -2, -1, 0, 2, 4, 6]

filtered_numbers = [num for num in numbers if num <= 0]
print(filtered_numbers)
print()

# 2. Flatten List
list_of_lists = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

res = [num for lst in list_of_lists for num in lst]
print(res)
print()

# 3. Create List of Tuples
res = [(i, i ** 0, i ** 1, i ** 2, i ** 3, i ** 4, i ** 5) for i in range(11)]
print(res)
print()


# 4. Transform Countries List
countries = [
    [("Finland", "Helsinki")],
    [("Sweden", "Stockholm")],
    [("Norway", "Oslo")]
]

res = [[country.upper(), country[:3].upper(), city.upper()] for place in countries for country, city in place]
print(res)
print()


# 5. Convert Countries to Dictionaries
res = [{"country": country.upper(), "city": city.upper()} for place in countries for country, city in place]
print(res)
print()

# 6. Concatenate Names
names = [
    [("Asabeneh", "Yetayeh")],
    [("David", "Smith")],
    [("Donald", "Trump")],
    [("Bill", "Gates")]
]

res = [f"{first} {last}" for full_name in names for first, last in full_name]
print(res)
print()

# 7. Calculate Slope and Y-Intercept With Lambda
slope = lambda x1, y1, x2, y2: (y2 - y1) / (x2 - x1)
yint = lambda x1, y1, x2, y2: y1 - slope(x1, y1, x2, y2) * x1