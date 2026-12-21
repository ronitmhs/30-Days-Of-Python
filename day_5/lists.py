# Day 5: Lists

from data.countries import countries


# Level 1

# 1. Empty List
empty_list = []
print("Empty list:", empty_list)

# 2. List With More Than Five Items
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print("List:", my_list)

# 3. List Length
print("List length:", len(my_list))

# 4. First, Middle, and Last Items
print("First item:", my_list[0])
print("Middle item:", my_list[len(my_list) // 2])
print("Last item:", my_list[-1])

# 5. Mixed Data Types
mixed_data_types = [
    "Ronit Shah",
    21,
    5.5,
    "Single",
    "xxxx xxxx, Milpitas, CA 95035"
]
print("Mixed data types:", mixed_data_types)

# 6. IT Companies
it_companies = [
    "Facebook",
    "Google",
    "Microsoft",
    "Apple",
    "IBM",
    "Oracle",
    "Amazon"
]

# 7. Print IT Companies
print("IT companies:", it_companies)

# 8. Number of IT Companies
print("Number of IT companies:", len(it_companies))

# 9. First, Middle, and Last Company
print("First company:", it_companies[0])
print("Middle company:", it_companies[len(it_companies) // 2])
print("Last company:", it_companies[-1])

# 10. Modify a Company
it_companies[5] = "Tesla"
print("After modification:", it_companies)

# 11. Add an IT Company
it_companies.append("ARM")
print("After adding ARM:", it_companies)

# 12. Insert an IT Company in the Middle
it_companies.insert(len(it_companies) // 2, "Intel")
print("After inserting Intel:", it_companies)

# 13. Change a Company Name to Uppercase
it_companies[3] = it_companies[3].upper()
print("After uppercase:", it_companies)

# 14. Join IT Companies
print("Joined companies:", "#;  ".join(it_companies))

# 15. Check if a Company Exists
company_to_check = "Google"
print(
    f"Does {company_to_check} exist?",
    company_to_check in it_companies
)

# 16. Sort IT Companies
it_companies.sort()
print("Sorted companies:", it_companies)

# 17. Reverse IT Companies
it_companies.reverse()
print("Reversed companies:", it_companies)

# 18. First Three Companies
first_three_companies = it_companies[:3]
print("First three companies:", first_three_companies)

# 19. Last Three Companies
last_three_companies = it_companies[-3:]
print("Last three companies:", last_three_companies)

# 20. Middle Company or Companies
middle_index = len(it_companies) // 2

if len(it_companies) % 2 == 0:
    middle_companies = it_companies[middle_index - 1:middle_index + 1]
else:
    middle_companies = [it_companies[middle_index]]

print("Middle company/companies:", middle_companies)

# 21. Remove First Company
it_companies.pop(0)
print("After removing first company:", it_companies)

# 22. Remove Middle Company or Companies
middle_index = len(it_companies) // 2

if len(it_companies) % 2 == 0:
    it_companies.pop(middle_index - 1)
    it_companies.pop(middle_index - 1)
else:
    it_companies.pop(middle_index)

print("After removing middle company/companies:", it_companies)

# 23. Remove Last Company
it_companies.pop()
print("After removing last company:", it_companies)

# 24. Remove All Companies
it_companies.clear()
print("After clearing companies:", it_companies)

# 25. Delete IT Companies List
del it_companies

# 26. Join Front-End and Back-End Lists
front_end = ["HTML", "CSS", "JS", "React", "Redux"]
back_end = ["Node", "Express", "MongoDB"]

full_stack = front_end + back_end
print("Full stack:", full_stack)

# 27. Copy Full Stack and Insert Python and SQL
full_stack_copy = full_stack.copy()
redux_index = full_stack_copy.index("Redux")

full_stack_copy.insert(redux_index + 1, "Python")
full_stack_copy.insert(redux_index + 2, "SQL")

print("Updated full stack:", full_stack_copy)


# Level 2

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# 1. Sort Ages and Find Minimum and Maximum
ages.sort()

min_age = min(ages)
max_age = max(ages)

print("Sorted ages:", ages)
print("Minimum age:", min_age)
print("Maximum age:", max_age)

# 2. Add Minimum and Maximum Ages Again
ages.extend([min_age, max_age])
ages.sort()

print("Ages with min and max added:", ages)

# 3. Median Age
middle_index = len(ages) // 2

if len(ages) % 2 == 0:
    median_age = (
        ages[middle_index - 1] + ages[middle_index]
    ) / 2
else:
    median_age = ages[middle_index]

print("Median age:", median_age)

# 4. Average Age
average_age = sum(ages) / len(ages)
print("Average age:", average_age)

# 5. Age Range
range_of_ages = max_age - min_age
print("Age range:", range_of_ages)

# 6. Compare Minimum and Maximum Differences From Average
min_diff = abs(min_age - average_age)
max_diff = abs(max_age - average_age)

print("Minimum difference from average:", min_diff)
print("Maximum difference from average:", max_diff)


# Level 3

# 1. Middle Country or Countries
middle_index = len(countries) // 2

if len(countries) % 2 == 0:
    middle_countries = countries[middle_index - 1:middle_index + 1]
else:
    middle_countries = [countries[middle_index]]

print("Middle country/countries:", middle_countries)

# 2. Split Countries Into Two Halves
split_index = (len(countries) + 1) // 2

first_half = countries[:split_index]
second_half = countries[split_index:]

print("First half:", first_half)
print("Second half:", second_half)

# 3. Country Unpacking
country_list = [
    "China",
    "Russia",
    "USA",
    "Finland",
    "Sweden",
    "Norway",
    "Denmark"
]

china, russia, usa, *scandic_countries = country_list

print("China:", china)
print("Russia:", russia)
print("USA:", usa)
print("Scandic countries:", scandic_countries)