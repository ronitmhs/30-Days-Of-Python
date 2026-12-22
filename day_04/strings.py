# Day 4: Strings


# 1. Concatenate "Thirty Days Of Python"
challenge = " ".join(["Thirty", "Days", "Of", "Python"])
print("Challenge:", challenge)

# 2. Concatenate "Coding For All"
coding_for_all = " ".join(["Coding", "For", "All"])
print("Concatenated string:", coding_for_all)

# 3. Company Variable
company = "Coding For All"

# 4. Print Company
print("Company:", company)

# 5. Company String Length
print("Company length:", len(company))

# 6. Uppercase
print("Uppercase:", company.upper())

# 7. Lowercase
print("Lowercase:", company.lower())

# 8. String Formatting Methods
print("Capitalized:", company.capitalize())
print("Title case:", company.title())
print("Swap case:", company.swapcase())

# 9. Slice First Word
print("Without first word:", company[7:])

# 10. Find "Coding"
print("Index of 'Coding':", company.index("Coding"))

# 11. Replace "Coding" with "Python"
print("Replace 'Coding':", company.replace("Coding", "Python"))

# 12. Replace "Everyone" with "All"
print(
    "Replace 'Everyone':",
    "Python For Everyone".replace("Everyone", "All")
)

# 13. Split by Spaces
print("Split by spaces:", company.split(" "))

# 14. Split by Commas
companies = "Facebook, Google, Microsoft, Apple, IBM, Oracle, Amazon"
print("Split by commas:", companies.split(","))

# 15. Character at Index 0
print("Character at index 0:", company[0])

# 16. Last Index
print("Last index:", len(company) - 1)

# 17. Character at Index 10
print("Character at index 10:", company[10])

# 18. "Python For Everyone" Acronym
abbr = "".join([word[0] for word in "Python For Everyone".split()])
print("Python For Everyone acronym:", abbr)

# 19. "Coding For All" Acronym
abbr2 = "".join([word[0] for word in "Coding For All".split()])
print("Coding For All acronym:", abbr2)

# 20. First Occurrence of "C"
print("First occurrence of 'C':", company.index("C"))

# 21. First Occurrence of "F"
print("First occurrence of 'F':", company.index("F"))

# 22. Last Occurrence of "l"
coding_for_all_people = "Coding For All People"
print(
    "Last occurrence of 'l':",
    coding_for_all_people.rfind("l")
)

# 23. First Occurrence of "because"
sentence = "You cannot end a sentence with because because because is a conjunction"
first_index = sentence.index("because")
print("First occurrence of 'because':", first_index)

# 24. Last Occurrence of "because"
last_index = sentence.rindex("because")
print("Last occurrence of 'because':", last_index)

# 25. Slice "because because because"
because_phrase = sentence[first_index:last_index + len("because")]
print("Sliced phrase:", because_phrase)

# 26-27. Duplicates of Exercises 23 and 25

# 28. Starts With "Coding"
print("Starts with 'Coding':", company.startswith("Coding"))

# 29. Ends With "coding"
print("Ends with 'coding':", company.endswith("coding"))

# 30. Remove Leading and Trailing Spaces
spaced_company = "   Coding For All      "
print("Stripped string:", spaced_company.strip())

# 31. Valid Identifiers
print(
    "'30DaysOfPython' is a valid identifier:",
    "30DaysOfPython".isidentifier()
)
print(
    "'thirty_days_of_python' is a valid identifier:",
    "thirty_days_of_python".isidentifier()
)

# 32. Join Python Libraries
libraries = ["Django", "Flask", "Bottle", "Pyramid", "Falcon"]
print("Joined libraries:", " # ".join(libraries))

# 33. New Line Escape Sequence
print("I am enjoying this challenge.\nI just wonder what is next.")

# 34. Tab Escape Sequence
print("Name\tAge\tCountry\tCity")
print("Asabeneh\t250\tFinland\tHelsinki")

# 35. String Formatting: Circle Area
radius = 10
area = 3.14 * radius ** 2
print(
    f"The area of a circle with radius {radius} "
    f"is {area:g} meters square."
)

# 36. String Formatting: Arithmetic
num1, num2 = 8, 6

print(f"{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")
print(f"{num1} / {num2} = {num1 / num2:.2f}")
print(f"{num1} % {num2} = {num1 % num2}")
print(f"{num1} // {num2} = {num1 // num2}")
print(f"{num1} ** {num2} = {num1 ** num2}")