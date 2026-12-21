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
height = float(input("Enter height: "))
area = 0.5 * base * height
print(f"The area of the triangle is {area:g}\n")

# 5. Triangle Perimeter
side_a = float(input("Enter side a: "))
side_b = float(input("Enter side b: "))
side_c = float(input("Enter side c: "))
perimeter = side_a + side_b + side_c
print(f"The perimeter of the triangle is {perimeter:g}\n")

# 6. Rectangle Area and Perimeter
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
area = length * width
perimeter = 2 * (length + width)
print(f"The area of the rectangle is {area:g}")
print(f"The perimeter of the rectangle is {perimeter:g}\n")

# 7. Circle Area and Circumference
radius = float(input("Enter radius of circle: "))
pi = 3.14
area = pi * radius ** 2
circumference = 2 * pi * radius
print(f"The area of the circle is {area:g}")
print(f"The circumference of the circle is {circumference:g}\n")

# 8. Slope and Intercepts
slope_task_8 = 2
x_intercept = 1
y_intercept = -2

# 9. Slope and Euclidean Distance
slope_task_9 = (10 - 2) / (6 - 2)
euclidean_distance = math.sqrt((6 - 2) ** 2 + (10 - 2) ** 2)

# 10. Compare Slopes
print(f"The slope in task 8 is {slope_task_8}")
print(f"The slope in task 9 is {slope_task_9}\n")

# 11. Quadratic Equation
for x in range(-10, 10):
    y = x ** 2 + 6 * x + 9
    if y == 0:
        print(f"The value of x when y is 0 is {x}\n")

# 12. String Length Comparison
print(f"Length of 'python': {len('python')}")
print(f"Length of 'dragon': {len('dragon')}")
print(f"Are the lengths different? {len('python') != len('dragon')}\n")

# 13. Check Substring in Both Words
if "on" in "python" and "on" in "dragon":
    print("'on' is found in both 'python' and 'dragon'.\n")
else:
    print("'on' is not found in both 'python' and 'dragon'.\n")

# 14. Check Substring in Sentence
sentence = "I hope this course is not full of jargon."
if "jargon" in sentence:
    print("'jargon' is found in the sentence.\n")
else:
    print("'jargon' is not found in the sentence.\n")

# 15. Falsy Substring Check
print(f"'on' is not in both words: {'on' not in 'python' and 'on' not in 'dragon'}\n")

# 16. Type Conversion
length_python = len("python")
length_python_float = float(length_python)
length_python_str = str(length_python_float)

# 17. Even Number Check
number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is an even number.\n")
else:
    print(f"{number} is not an even number.\n")

# 18. Floor Division Comparison
floor_division = 7 // 3
if floor_division == int(2.7):
    print("The floor division of 7 by 3 is equal to the int converted value of 2.7.\n")
else:
    print("The floor division of 7 by 3 is not equal to the int converted value of 2.7.\n")

# 19. Type Comparison
if type("10") == type(10):
    print("The type of '10' is equal to the type of 10.\n")
else:
    print("The type of '10' is not equal to the type of 10.\n")

# 20. Numeric Conversion
if int(float("9.8")) == 10:
    print("int('9.8') is equal to 10.\n")
else:
    print("int('9.8') is not equal to 10.\n")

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