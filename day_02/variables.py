# Day 2: Variables and Built-in Functions

import math


# Level 1

# 1-2. Challenge Header
# Day 2: 30 Days of Python Programming

# 3. First Name
first_name = "Ronit"

# 4. Last Name
last_name = "Shah"

# 5. Full Name
full_name = "Ronit Shah"

# 6. Country
country = "United States"

# 7. City
city = "Milpitas"

# 8. Age
age = 21

# 9. Year
year = 2023

# 10. Marriage Status
is_married = False

# 11. Boolean Variable
is_true = True

# 12. Light Status
is_light_on = True

# 13. Multiple Assignment
a, b = "a", "b"


# Level 2

# 1. Variable Data Types
print("First name type:", type(first_name))
print("Last name type:", type(last_name))
print("Full name type:", type(full_name))
print("Country type:", type(country))
print("City type:", type(city))
print("Age type:", type(age))
print("Year type:", type(year))
print("Marriage status type:", type(is_married))
print("is_true type:", type(is_true))
print("Light status type:", type(is_light_on))
print("a type:", type(a))
print("b type:", type(b))

# 2. First Name Length
print("First name length:", len(first_name))

# 3. Compare Name Lengths
if len(first_name) > len(last_name):
    print("First name is longer than last name.")
elif len(first_name) < len(last_name):
    print("Last name is longer than first name.")
else:
    print("First name and last name have the same length.")

# 4. Numbers
num_one, num_two = 5, 4

# 5. Addition
total = num_one + num_two
print("Total:", total)

# 6. Subtraction
diff = num_one - num_two
print("Difference:", diff)

# 7. Multiplication
product = num_one * num_two
print("Product:", product)

# 8. Division
division = num_one / num_two
print("Division:", division)

# 9. Modulus
remainder = num_two % num_one
print("Remainder:", remainder)

# 10. Exponentiation
exp = num_one ** num_two
print("Exponentiation:", exp)

# 11. Floor Division
floor_division = num_one // num_two
print("Floor division:", floor_division)

# 12. Circle Calculations
radius = 30

area_of_circle = math.pi * radius ** 2
circum_of_circle = 2 * math.pi * radius

print(f"Area of circle: {area_of_circle:g}")
print(f"Circumference of circle: {circum_of_circle:g}")

user_radius = float(input("Enter the radius of the circle: "))
user_area_of_circle = math.pi * user_radius ** 2

print(f"Area with user radius: {user_area_of_circle:g}")

# 13. User Information
user_first_name = input("Enter your first name: ")
user_last_name = input("Enter your last name: ")
user_country = input("Enter your country: ")
user_age = int(input("Enter your age: "))

print(
    f"User: {user_first_name} {user_last_name}, "
    f"{user_age}, {user_country}"
)

# 14. Python Keywords
help("keywords")