# Day 2: 30 Days of Python programming

import math

# 3. Declare a first name variable and assign a value to it
first_name = 'Ronit'

# 4. Declare a last name variable and assign a value to it
last_name = 'Shah'

# 5. Declare a full name variable and assign a value to it
full_name = 'Ronit Shah'

# 6. Declare a country variable and assign a value to it
country = 'United States'

# 7. Declare a city variable and assign a value to it
city = 'Milpitas'

# 8. Declare an age variable and assign a value to it
age = 21

# 9. Declare a year variable and assign a value to it
year = 2023

# 10. Declare a variable is_married and assign a value to it
is_married = False

# 11. Declare a variable is_true and assign a value to it
is_true = True

# 12. Declare a variable is_light_on and assign a value to it
is_light_on = True

# 13. Declare multiple variables on one line
a, b = "a", "b"


# 1. Check the data type of all your variables using type() built-in function
print(type(first_name))
print(type(last_name))
print(type(full_name))
print(type(country))
print(type(city))
print(type(age))
print(type(year))
print(type(is_married))
print(type(is_true))
print(type(is_light_on))
print(type(a))
print(type(b))

# 2. Using the len() built-in function, find the length of your first name
print(len(first_name))

# 3. Compare the length of your first name and your last name
if len(first_name) > len(last_name):
    print("First name is longer than last name")
elif len(first_name) < len(last_name):
    print("Last name is longer than first name")
else:
    print("First name and last name have the same length")

# 4. Declare 5 as num_one and 4 as num_two
num_one, num_two = 5, 4

# 5. Add num_one and num_two and assign the value to a variable total
total = num_one + num_two

# 6. Subtract num_two from num_one and assign the value to a variable diff
diff = num_one - num_two

# 7. Multiply num_two and num_one and assign the value to a variable product
product = num_one * num_two

# 8. Divide num_one by num_two and assign the value to a variable division
division = num_one / num_two

# 9. Use modulus division to find num_two divided by num_one and assign the value to a variable remainder
remainder = num_two % num_one

# 10. Calculate num_one to the power of num_two and assign the value to a variable exp
exp = num_one ** num_two

# 11. Find floor division of num_one by num_two and assign the value to a variable floor_division
floor_division = num_one // num_two

# 12. The radius of a circle is 30 meters.
# Calculate the area of a circle and assign the value to a variable name of area_of_circle
area_of_circle = math.pi * math.pow(30, 2)
# Calculate the circumference of a circle and assign the value to a variable name of circum_of_circle
circum_of_circle = 2 * math.pi * 30
# Take radius as user input and calculate the area.
radius = float(input("Enter the radius of the circle: "))
user_area_of_circle = math.pi * math.pow(radius, 2)

# 13. Use the built-in input function to get first name, last name, country and age from a user and store the value to their corresponding variable names
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
country = input("Enter your country: ")
age = int(input("Enter your age: "))

# 14. Run help('keywords') in Python shell or in your file to check for the Python reserved words or keywords
help('keywords')