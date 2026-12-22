# Day 8: Dictionaries


# 1. Empty Dog Dictionary
dog = {}

# 2. Add Dog Information
dog["name"] = "Daisy"
dog["color"] = "orange"
dog["breed"] = "Pomeranian"
dog["legs"] = 4
dog["age"] = 3

# 3. Student Dictionary
student = {
    "first_name": "Ronit",
    "last_name": "Shah",
    "gender": "male",
    "age": 21,
    "marital_status": "single",
    "skills": ["Python", "SQL", "Excel", "R", "Tableau"],
    "country": "USA",
    "city": "Milpitas",
    "address": "123 Main Street"
}

# 4. Student Dictionary Length
print("Student dictionary length:", len(student))

# 5. Skills Value and Data Type
skills = student["skills"]

print("Skills:", skills)
print("Skills type:", type(skills))

# 6. Add Skills
student["skills"].append("Git")
print("Updated skills:", student["skills"])

# 7. Dictionary Keys as a List
student_keys = list(student.keys())
print("Keys:", student_keys)

# 8. Dictionary Values as a List
student_values = list(student.values())
print("Values:", student_values)

# 9. Dictionary Items as a List of Tuples
student_items = list(student.items())
print("Items:", student_items)

# 10. Delete a Dictionary Item
del student["address"]
print("Student after deleting address:", student)

# 11. Delete a Dictionary
del dog