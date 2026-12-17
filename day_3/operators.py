# Day 3: Operators

import math

# 1. Declare your age as integer variable
age = 21

# 2. Declare your height as a float variable
height = 5.5

# 3. Declare a variable that store a complex number
complex_num = 2 + 3j

# 4. Write a script that prompts the user to enter base and height of the triangle and calculate an area of this triangle (area = 0.5 x b x h).
base = float(input("Enter base: "))
height = float(input("Enter height: "))
area = 0.5 * base * height
print(f"The area of the triangle is {area:g}\n")

# 5. Write a script that prompts the user to enter side a, side b, and side c of the triangle. Calculate the perimeter of the triangle (perimeter = a + b + c).
side_a = float(input("Enter side a: "))
side_b = float(input("Enter side b: "))
side_c = float(input("Enter side c: "))
perimeter = side_a + side_b + side_c
print(f"The perimeter of the triangle is {perimeter:g}\n")

# 6. Get length and width of a rectangle using prompt. Calculate its area (area = length x width) and perimeter (perimeter = 2 x (length + width))
length = float(input("Enter length of rectangle: "))
width = float(input("Enter width of rectangle: "))
area = length * width
print(f"The area of the rectangle is {area:g}")
perimeter = 2 * (length + width)
print(f"The perimeter of the rectangle is {perimeter:g}\n")

# 7. Get radius of a circle using prompt. Calculate the area (area = pi x r x r) and circumference (c = 2 x pi x r) where pi = 3.14.
radius = float(input("Enter radius of circle: "))
pi = 3.14
area = pi * radius ** 2
print(f"The area of the circle is {area:g}")
circumference = 2 * pi * radius
print(f"The circumference of the circle is {circumference:g}\n")

# 8. Calculate the slope, x-intercept and y-intercept of y = 2x -2
slope_task_8 = 2
x_intercept = 1
y_intercept = -2

# 9. Slope is (m = y2-y1/x2-x1). Find the slope and Euclidean distance between point (2, 2) and point (6,10)
slope_task_9 = (10 - 2) / (6 - 2)
euclidean_distance = math.sqrt(math.pow(6 - 2, 2) + math.pow(10 - 2, 2))

# 10. Compare the slopes in tasks 8 and 9.
print(f"The slope in task 8 is {slope_task_8}")
print(f"The slope in task 9 is {slope_task_9}\n")

# 11. Calculate the value of y (y = x^2 + 6x + 9). Try to use different x values and figure out at what x value y is going to be 0.
for x in range(-10, 10):
    y = x**2 + 6*x + 9
    if y == 0:
        print(f"The value of x when y is 0 is {x}\n")
        
# 12. Find the length of 'python' and 'dragon' and make a falsy comparison statement.
print(f"Length of 'python': {len('python')}")
print(f"Length of 'dragon': {len('dragon')}")
print(f"Are the lengths different? {len('python') != len('dragon')}\n")
    
# 13. Use and operator to check if 'on' is found in both 'python' and 'dragon'
if 'on' in 'python' and 'on' in 'dragon':
    print("'on' is found in both 'python' and 'dragon'.\n")
else:
    print("'on' is not found in both 'python' and 'dragon'.\n")
    
# 14. I hope this course is not full of jargon. Use in operator to check if jargon is in the sentence.
sentence = "I hope this course is not full of jargon."
if 'jargon' in sentence:
    print("'jargon' is found in the sentence.\n")
else:
    print("'jargon' is not found in the sentence.\n")
    
# 15. There is no 'on' in both dragon and python
print(f"'on' is not in both words: {'on' not in 'python' and 'on' not in 'dragon'}\n")
    
# 16. Find the length of the text python and convert the value to float and convert it to string
length_python = len("python")
length_python_float = float(length_python)
length_python_str = str(length_python_float)

# 17. Even numbers are divisible by 2 and the remainder is zero. How do you check if a number is even or not using python?
number = int(input("Enter a number: "))
if number % 2 == 0:
    print(f"{number} is an even number.\n")
else:
    print(f"{number} is not an even number.\n")

# 18. Check if the floor division of 7 by 3 is equal to the int converted value of 2.7.
floor_division = 7 // 3
if floor_division == int(2.7):
    print("The floor division of 7 by 3 is equal to the int converted value of 2.7.\n")
else:
    print("The floor division of 7 by 3 is not equal to the int converted value of 2.7.\n")

# 19. Check if type of '10' is equal to type of 10
if type('10') == type(10):
    print("The type of '10' is equal to the type of 10.\n")
else:
    print("The type of '10' is not equal to the type of 10.\n")

# 20. Check if int('9.8') is equal to 10
if int(float('9.8')) == 10:
    print("int('9.8') is equal to 10.\n")
else:
    print("int('9.8') is not equal to 10.\n")
    
# 21. Write a script that prompts the user to enter hours and rate per hour. Calculate pay of the person?
hours = float(input("Enter hours: "))
rate_per_hour = float(input("Enter rate per hour: "))
pay = hours * rate_per_hour
print(f"Your weekly earning is {pay:g}\n")

# 22. Write a script that prompts the user to enter number of years. Calculate the number of seconds a person can live. Assume a person can live hundred years
years_lived = int(input("Enter number of years you have lived: "))
seconds_lived = years_lived * 365 * 24 * 60 * 60
print(f"You have lived for {seconds_lived} seconds.\n")

# 23. Write a Python script that displays the following table
# 1 1 1 1 1
# 2 1 2 4 8
# 3 1 3 9 27
# 4 1 4 16 64
# 5 1 5 25 125
for i in range(1, 6):
    print(f"{i} 1 {i} {i**2} {i**3}")