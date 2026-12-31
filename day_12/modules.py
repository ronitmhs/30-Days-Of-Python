# Day 12: Modules

import random
import string


# 1. Generate Random User ID
def random_user_id():
    chars = string.ascii_letters + string.digits
    user_id = "".join(random.choices(chars, k=6))
        
    return user_id

# 2. Generate User IDs From Input
def user_id_gen_by_user():
    num_chars = int(input("Number of characters per ID: "))
    num_ids = int(input("Number of IDs: "))
    user_ids = []
    
    chars = string.ascii_letters + string.digits
    
    for _ in range(num_ids):
        user_ids.append("".join(random.choices(chars, k=num_chars)))
    
    return "\n".join(user_ids)

# 3. Generate Random RGB Color
def rgb_color_gen():
    r, g, b = [random.randint(0, 255) for _ in range(3)]
    return f"rgb({r},{g},{b})"


# Level 2

# 1. Generate Hexadecimal Colors
def list_of_hexa_colors(n):
    chars = "0123456789abcdef"
    colors = []
    
    for _ in range(n):
        color = "".join(random.choices(chars, k=6))
        color = "#" + color
        colors.append(color)
        
    return colors

# 2. Generate RGB Colors
def list_of_rgb_colors(n):
    colors = []

    for _ in range(n):
        colors.append(rgb_color_gen())

    return colors

# 3. Generate Hexadecimal or RGB Colors
def generate_colors(format, n):
    if format == "hexa":
        return list_of_hexa_colors(n)
    elif format == "rgb":
        return list_of_rgb_colors(n)
    else:
        raise ValueError("Format must be 'hexa' or 'rgb'.")


# Level 3

# 1. Shuffle List
def shuffle_list(lst):
    shuffled = lst.copy()
    random.shuffle(shuffled)
    return shuffled

# 2. Generate Seven Unique Random Numbers
def unique_random_numbers():
    return random.sample(range(10), 7)