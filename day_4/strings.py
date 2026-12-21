# Day 4: Strings


# 1. Concatenate "Thirty Days Of Python"
print(" ".join(["Thirty", "Days", "Of", "Python"]))

# 2. Concatenate "Coding For All"
print(" ".join(["Coding", "For", "All"]))

# 3. Company Variable
company = "Coding For All"

# 4. Print Company
print(company)

# 5. Company String Length
print(len(company))

# 6. Uppercase
print(company.upper())

# 7. Lowercase
print(company.lower())

# 8. String Formatting Methods
print(company.capitalize())
print(company.title())
print(company.swapcase())

# 9. Slice First Word
print(company[7:])

# 10. Find "Coding"
print(company.index("Coding"))

# 11. Replace "Coding" with "Python"
print(company.replace("Coding", "Python"))

# 12. Replace "Everyone" with "All"
print("Python For Everyone".replace("Everyone", "All"))

# 13. Split by Spaces
print(company.split(" "))

# 14. Split by Commas
print("Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon".split(","))

# 15. Character at Index 0
print(company[0])

# 16. Last Index
print(len(company) - 1)

# 17. Character at Index 10
print(company[10])

# 18. "Python For Everyone" Acronym
abbr = "".join([word[0] for word in "Python For Everyone".split()])
print(abbr)

# 19. "Coding For All" Acronym
abbr2 = "".join([word[0] for word in "Coding For All".split()])
print(abbr2)

# 20. First Occurrence of "C"
print(company.index("C"))

# 21. First Occurrence of "F"
print(company.index("F"))

# 22. Last Occurrence of "l"
print("Coding For All People".rfind("l"))

# 23. First Occurrence of "because"
sentence = "You cannot end a sentence with because because because is a conjunction"
first_index = sentence.index("because")
print(first_index)

# 24. Last Occurrence of "because"
last_index = sentence.rindex("because")
print(last_index)

# 25. Slice "because because because"
print(sentence[first_index:last_index + len("because")])

# 26-27. Duplicates of Exercises 23 and 25

# 28. Starts With "Coding"
print(company.startswith("Coding"))

# 29. Ends With "coding"
print(company.endswith("coding"))

# 30. Remove Leading and Trailing Spaces
print("   Coding For All      ".strip())

# 31. Valid Identifiers
print("30DaysOfPython".isidentifier())  # False
print("thirty_days_of_python".isidentifier())  # True

# 32. Join Python Libraries
libraries = ["Django", "Flask", "Bottle", "Pyramid", "Falcon"]
print(" # ".join(libraries))

# 33. New Line Escape Sequence
print("I am enjoying this challenge.\nI just wonder what is next.")

# 34. Tab Escape Sequence
print("Name\tAge\tCountry\tCity\nAsabeneh\t250\tFinland\tHelsinki")

# 35. String Formatting: Circle Area
radius = 10
area = 3.14 * radius ** 2
print(f"The area of a circle with radius {radius} is {area:g} meters square.")

# 36. String Formatting: Arithmetic
num1, num2 = 8, 6
print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2:.2f}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} // {num2} = {num1 // num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")