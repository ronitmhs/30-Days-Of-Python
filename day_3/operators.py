# Day 3: Operators

import math


# 1. Age
age = 21

# 2. Height
height = 5.5

# 3. Complex Number
complex_num = 2 + 3j

# 4. Triangle Area
base = float(input("Enter base: "))
triangle_height = float(input("Enter height: "))

triangle_area = 0.5 * base * triangle_height

print(f"The area of the triangle is {triangle_area:g}\n")

# 5. Triangle Perimeter
side_a = float(input("Enter side a: "))
side_b = float(input("Enter side b: "))
side_c = float(input("Enter side c: "))

triangle_perimeter = side_a + side_b + side_c

print(f"The perimeter of the triangle is {triangle_perimeter:g}\n")

# 6. Rectangle Area and Perimeter
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))

rectangle_area = length * width
rectangle_perimeter = 2 * (length + width)

print(f"The area of the rectangle is {rectangle_area:g}")
print(f"The perimeter of the rectangle is {rectangle_perimeter:g}\n")

# 7. Circle Area and Circumference
radius = float(input("Enter radius of circle: "))
pi = 3.14

circle_area = pi * radius ** 2
circumference = 2 * pi * radius

print(f"The area of the circle is {circle_area:g}")
print(f"The circumference of the circle is {circumference:g}\n")

# 8. Slope and Intercepts
slope_task_8 = 2
x_intercept = 1
y_intercept = -2

print("Slope:", slope_task_8)
print("X-intercept:", x_intercept)
print("Y-intercept:", y_intercept)

# 9. Slope and Euclidean Distance
slope_task_9 = (10 - 2) / (6 - 2)
euclidean_distance = math.sqrt((6 - 2) ** 2 + (10 - 2) ** 2)

print("Slope between points:", slope_task_9)
print(f"Euclidean distance: {euclidean_distance:g}\n")

# 10. Compare Slopes
print("Slopes are equal:", slope_task_8 == slope_task_9)

# 11. Quadratic Equation
for x in range(-10, 10):
    y = x ** 2 + 6 * x + 9

    if y == 0:
        print(f"The value of x when y is 0 is {x}\n")

# 12. String Length Comparison
python_length = len("python")
dragon_length = len("dragon")

print("Length of 'python':", python_length)
print("Length of 'dragon':", dragon_length)
print("Lengths are different:", python_length != dragon_length)

# 13. Check Substring in Both Words
contains_on = "on" in "python" and "on" in "dragon"
print("'on' is in both 'python' and 'dragon':", contains_on)

# 14. Check Substring in Sentence
sentence = "I hope this course is not full of jargon."
print("'jargon' is in the sentence:", "jargon" in sentence)

# 15. Falsy Substring Check
no_on_in_both = "on" not in "python" and "on" not in "dragon"
print("'on' is not in both words:", no_on_in_both)

# 16. Type Conversion
length_python = len("python")
length_python_float = float(length_python)
length_python_str = str(length_python_float)

print("Integer:", length_python)
print("Float:", length_python_float)
print("String:", length_python_str)

# 17. Even Number Check
number = int(input("Enter a number: "))

if number % 2 == 0:
    print(f"{number} is an even number.\n")
else:
    print(f"{number} is not an even number.\n")

# 18. Floor Division Comparison
floor_division = 7 // 3
converted_value = int(2.7)

print(
    "Floor division equals converted value:",
    floor_division == converted_value
)

# 19. Type Comparison
print("Types are equal:", type("10") == type(10))

# 20. Numeric Conversion
converted_number = int(float("9.8"))
print("Converted value equals 10:", converted_number == 10)

# 21. Weekly Pay
hours = float(input("Enter hours: "))
rate_per_hour = float(input("Enter rate per hour: "))

pay = hours * rate_per_hour

print(f"Your weekly earning is {pay:g}\n")

# 22. Seconds Lived
years_lived = int(input("Enter number of years you have lived: "))
seconds_lived = years_lived * 365 * 24 * 60 * 60

print(f"You have lived for {seconds_lived} seconds.\n")

# 23. Number Table
for i in range(1, 6):
    print(f"{i} 1 {i} {i ** 2} {i ** 3}")