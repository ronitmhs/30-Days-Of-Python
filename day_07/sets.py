# Day 7: Sets


# Starting Data
it_companies = {
    "Facebook",
    "Google",
    "Microsoft",
    "Apple",
    "IBM",
    "Oracle",
    "Amazon"
}

A = {19, 22, 24, 20, 25, 26}
B = {19, 22, 20, 25, 26, 24, 28, 27}
ages = [22, 19, 24, 25, 26, 24, 25, 24]


# Level 1

# 1. Set Length
print("Number of IT companies:", len(it_companies))

# 2. Add Twitter
it_companies.add("Twitter")
print("After adding Twitter:", it_companies)

# 3. Add Multiple Companies
it_companies.update(["Intel", "ARM", "NVIDIA"])
print("After adding multiple companies:", it_companies)

# 4. Remove a Company
it_companies.remove("NVIDIA")
print("After removing NVIDIA:", it_companies)

# 5. Remove vs. Discard
print(
    "remove() raises a KeyError if the item does not exist, "
    "while discard() does nothing."
)


# Level 2

# 1. Union of A and B
union_set = A.union(B)
print("Union of A and B:", union_set)

# 2. Intersection of A and B
intersection_set = A.intersection(B)
print("Intersection of A and B:", intersection_set)

# 3. Check if A Is a Subset of B
is_subset = A.issubset(B)
print("Is A a subset of B?", is_subset)

# 4. Check if A and B Are Disjoint
is_disjoint = A.isdisjoint(B)
print("Are A and B disjoint?", is_disjoint)

# 5. Union A with B and B with A
union_ab = A.union(B)
union_ba = B.union(A)

print("Union of A and B:", union_ab)
print("Union of B and A:", union_ba)

# 6. Symmetric Difference
symmetric_difference = A.symmetric_difference(B)
print("Symmetric difference:", symmetric_difference)

# 7. Delete Sets
del A
del B


# Level 3

# 1. Compare List and Set Lengths
ages_st = set(ages)

print("List length:", len(ages))
print("Set length:", len(ages_st))

if len(ages) > len(ages_st):
    print("The list is longer because duplicate ages are removed in the set.")
elif len(ages) < len(ages_st):
    print("The set is longer than the list.")
else:
    print("The list and set have the same length.")

# 2. Data Type Differences
print("String: ordered and immutable sequence of characters.")
print("List: ordered, mutable collection that allows duplicates.")
print("Tuple: ordered, immutable collection that allows duplicates.")
print("Set: unordered collection of unique elements.")

# 3. Unique Words
sentence = "I am a teacher and I love to inspire and teach people."

words = sentence.split()
unique_words = set(words)

print("Number of unique words:", len(unique_words))
print("Unique words:", unique_words)