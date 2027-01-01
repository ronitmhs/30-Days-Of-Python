# Day 18: Regular Expressions

import re
import keyword


# Level 1

# 1. Find Most Frequent Word
paragraph = 'I love teaching. If you do not love teaching what else can you love. I love Python if you do not love something which can give you all the capabilities to develop an application what else can you love.'

cleaned = re.sub(r"[.,]", "", paragraph)  # remove periods and commas
words = cleaned.split()
word_counts = {}

for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

result = [(count, word) for word, count in word_counts.items()]
print(sorted(result, reverse=True))
print()

# 2. Calculate Distance Between Particles
points = ["-12", "-4", "-3", "-1", "0", "4", "8"]

int_points = [int(point) for point in points]
distance = max(int_points) - min(int_points)
print(distance)
print()


# Level 2

# 1. Check Valid Python Variable
def is_valid_variable(var):
    if not re.fullmatch(r"[a-zA-Z_][a-zA-Z0-9_]*", var): 
        return False
    
    if keyword.iskeyword(var):
        return False
    
    return True


# Level 3

# 1. Clean Text and Find Three Most Frequent Words
sentence = '''%I $am@% a %tea@cher%, &and& I lo%#ve %tea@ching%;. There $is nothing; &as& mo@re rewarding as educa@ting &and& @emp%o@wering peo@ple. ;I found tea@ching m%o@re interesting tha@n any other %jo@bs. %Do@es thi%s mo@tivate yo@u to be a tea@cher!?'''

def clean_text(sentence):
    return re.sub(r"[%$@&#.,;!?]", "", sentence)

words = clean_text(sentence).split()
word_counts = {}

for word in words:
    if word in word_counts:
        word_counts[word] += 1
    else:
        word_counts[word] = 1

result = [(count, word) for word, count in word_counts.items()]
print(sorted(result, reverse=True)[:3])