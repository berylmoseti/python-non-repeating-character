def first_non_repeating_char(s):
    for char in s:
        if s.count(char) == 1:
            return char
    return None


print(first_non_repeating_char("Hello"))  
print(first_non_repeating_char("Swiss"))  
print(first_non_repeating_char("aabb"))   
