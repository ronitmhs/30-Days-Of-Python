# Day 9: Conditionals


# Level 1

# 1. Driving Age
user_age = int(input("Enter your age: "))

if user_age >= 18:
    print("You are old enough to learn to drive.")
else:
    print(f"You need {18 - user_age} more years to learn to drive.")

# 2. Age Comparison
my_age = 21
your_age = int(input("Enter your age: "))

if my_age > your_age:
    age_difference = my_age - your_age

    if age_difference == 1:
        print("I am 1 year older than you.")
    else:
        print(f"I am {age_difference} years older than you.")

elif your_age > my_age:
    age_difference = your_age - my_age

    if age_difference == 1:
        print("You are 1 year older than me.")
    else:
        print(f"You are {age_difference} years older than me.")

else:
    print("We are the same age!")

# 3. Number Comparison
a = float(input("Enter number one: "))
b = float(input("Enter number two: "))

if a > b:
    print(f"{a:g} is greater than {b:g}")
elif a < b:
    print(f"{a:g} is smaller than {b:g}")
else:
    print(f"{a:g} is equal to {b:g}")


# Level 2

# 1. Student Grade
score = float(input("Enter your score: "))

if 90 <= score <= 100:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
elif score >= 60:
    print("Grade: D")
elif score >= 0:
    print("Grade: F")
else:
    print("Invalid score.")

# 2. Season From Month
month = input("Enter the month: ").strip().lower()

if month in ("september", "october", "november"):
    print("The season is Autumn.")
elif month in ("december", "january", "february"):
    print("The season is Winter.")
elif month in ("march", "april", "may"):
    print("The season is Spring.")
elif month in ("june", "july", "august"):
    print("The season is Summer.")
else:
    print("Invalid month.")

# 3. Fruit Membership
fruits = ["banana", "orange", "mango", "lemon"]
fruit = input("Enter a fruit: ").strip().lower()

if fruit not in fruits:
    fruits.append(fruit)
    print(f"{fruit} did not exist in the list.")
    print("Updated fruits:", fruits)
else:
    print("That fruit already exists in the list.")


# Level 3

person = {
    "first_name": "Asabeneh",
    "last_name": "Yetayeh",
    "age": 250,
    "country": "Finland",
    "is_married": True,
    "skills": ["JavaScript", "React", "Node", "MongoDB", "Python"],
    "address": {
        "street": "Space street",
        "zipcode": "02210"
    }
}

# 1a. Middle Skill
if "skills" in person:
    skills = person["skills"]
    middle_skill = skills[len(skills) // 2]

    print("Middle skill:", middle_skill)
else:
    print("The person dictionary does not have a skills key.")

# 1b. Check Python Skill
if "skills" in person:
    has_python = "Python" in person["skills"]
    print("Has Python skill:", has_python)
else:
    print("The person dictionary does not have a skills key.")

# 1c. Developer Classification
skills = set(person.get("skills", []))

if skills == {"JavaScript", "React"}:
    print("He is a front end developer.")
elif {"React", "Node", "MongoDB"}.issubset(skills):
    print("He is a fullstack developer.")
elif {"Node", "Python", "MongoDB"}.issubset(skills):
    print("He is a backend developer.")
else:
    print("Unknown title.")

# 1d. Marriage and Country
if person["is_married"] and person["country"] == "Finland":
    print(f"{person['first_name']} {person['last_name']} lives in {person['country']}. He is married.")