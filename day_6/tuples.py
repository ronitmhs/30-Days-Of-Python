# Day 6: Tuples


# Level 1

# 1. Empty Tuple
empty_tuple = ()

# 2. Sibling Tuples
sisters = ("Divya", "Maahi")
brothers = ("Harsh", "Smit")

# 3. Join Sibling Tuples
siblings = sisters + brothers
print("Siblings:", siblings)

# 4. Number of Siblings
total_siblings = len(siblings)
print("Number of siblings:", total_siblings)

# 5. Family Members
family_members = siblings + ("Maulik", "Darshana")
print("Family members:", family_members)


# Level 2

# 1. Unpack Family Members
*siblings_unpacked, father, mother = family_members

print("Siblings:", siblings_unpacked)
print("Father:", father)
print("Mother:", mother)

# 2. Join Food Tuples
fruits = ("apple", "banana", "watermelon")
vegetables = ("carrot", "spinach", "potato", "onion")
animal_products = ("chicken", "beef")

food_stuff_tp = fruits + vegetables + animal_products
print("Food tuple:", food_stuff_tp)

# 3. Convert Food Tuple to List
food_stuff_lt = list(food_stuff_tp)
print("Food list:", food_stuff_lt)

# 4. Middle Item or Items
middle_index = len(food_stuff_lt) // 2

if len(food_stuff_lt) % 2 == 0:
    middle_items = food_stuff_lt[middle_index - 1:middle_index + 1]
else:
    middle_items = [food_stuff_lt[middle_index]]

print("Middle item(s):", middle_items)

# 5. First and Last Three Items
first_three_items = food_stuff_lt[:3]
last_three_items = food_stuff_lt[-3:]

print("First three items:", first_three_items)
print("Last three items:", last_three_items)

# 6. Delete Food Tuple
del food_stuff_tp

# 7. Nordic Country Membership
nordic_countries = ("Denmark", "Finland", "Iceland", "Norway", "Sweden")

print("Is Estonia a Nordic country?", "Estonia" in nordic_countries)
print("Is Iceland a Nordic country?", "Iceland" in nordic_countries)