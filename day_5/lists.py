# Day 5: Lists

from data.countries import countries


# Level 1

# 1. Empty List
empty_list = []

# 2. List With More Than Five Items
my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# 3. List Length
print(len(my_list))

# 4. First, Middle, and Last Items
print(my_list[0])
print(my_list[len(my_list) // 2])
print(my_list[-1])

# 5. Mixed Data Types
mixed_data_types = [
    "Ronit Shah",
    21,
    5.5,
    "Single",
    "xxxx xxxx, Milpitas, CA 95035"
]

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
print(it_companies)

# 8. Number of IT Companies
print(len(it_companies))

# 9. First, Middle, and Last Company
print(it_companies[0])
print(it_companies[len(it_companies) // 2])
print(it_companies[-1])

# 10. Modify a Company
it_companies[5] = "Tesla"
print(it_companies)

# 11. Add an IT Company
it_companies.append("ARM")

# 12. Insert an IT Company in the Middle
it_companies.insert(len(it_companies) // 2, "Intel")

# 13. Change a Company Name to Uppercase
it_companies[3] = it_companies[3].upper()

# 14. Join IT Companies
print("#;  ".join(it_companies))

# 15. Check if a Company Exists
company_to_check = "Google"

if company_to_check in it_companies:
    print(f"{company_to_check} exists in the list.")

# 16. Sort IT Companies
it_companies.sort()

# 17. Reverse IT Companies
it_companies.reverse()

# 18. First Three Companies
first_three_companies = it_companies[:3]

# 19. Last Three Companies
last_three_companies = it_companies[-3:]

# 20. Middle Company or Companies
middle_index = len(it_companies) // 2

if len(it_companies) % 2 == 0:
    middle_companies = it_companies[middle_index - 1:middle_index + 1]
else:
    middle_companies = [it_companies[middle_index]]

print(middle_companies)

# 21. Remove First Company
it_companies.pop(0)

# 22. Remove Middle Company or Companies
middle_index = len(it_companies) // 2

if len(it_companies) % 2 == 0:
    it_companies.pop(middle_index - 1)
    it_companies.pop(middle_index - 1)
else:
    it_companies.pop(middle_index)

# 23. Remove Last Company
it_companies.pop(-1)

# 24. Remove All Companies
it_companies.clear()

# 25. Delete IT Companies List
del it_companies

# 26. Join Front-End and Back-End Lists
front_end = ["HTML", "CSS", "JS", "React", "Redux"]
back_end = ["Node", "Express", "MongoDB"]

full_stack = front_end + back_end

# 27. Copy Full Stack and Insert Python and SQL
full_stack_copy = full_stack.copy()
redux_index = full_stack_copy.index("Redux")

full_stack_copy.insert(redux_index + 1, "Python")
full_stack_copy.insert(redux_index + 2, "SQL")


# Level 2

ages = [19, 22, 19, 24, 20, 25, 26, 24, 25, 24]

# 1. Sort Ages and Find Minimum and Maximum
ages.sort()

min_age = min(ages)
max_age = max(ages)

# 2. Add Minimum and Maximum Ages Again
ages.extend([min_age, max_age])
ages.sort()

# 3. Median Age
middle_index = len(ages) // 2

if len(ages) % 2 == 0:
    median_age = (
        ages[middle_index - 1] + ages[middle_index]
    ) / 2
else:
    median_age = ages[middle_index]

print(median_age)

# 4. Average Age
average_age = sum(ages) / len(ages)

# 5. Age Range
range_of_ages = max_age - min_age

# 6. Compare Minimum and Maximum Differences From Average
min_diff = abs(min_age - average_age)
max_diff = abs(max_age - average_age)

print(min_diff)
print(max_diff)


# Level 3

# 1. Middle Country or Countries
middle_index = len(countries) // 2

if len(countries) % 2 == 0:
    middle_countries = countries[middle_index - 1:middle_index + 1]
else:
    middle_countries = [countries[middle_index]]

print(middle_countries)

# 2. Split Countries Into Two Halves
split_index = (len(countries) + 1) // 2

first_half = countries[:split_index]
second_half = countries[split_index:]

print(first_half)
print(second_half)

# 3. Country Unpacking
country_list = ['China', 'Russia', 'USA', 'Finland', 'Sweden', 'Norway', 'Denmark']

china, russia, usa, *scandic_countries = country_list

print(china)
print(russia)
print(usa)
print(scandic_countries)