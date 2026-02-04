def middle_character(text):
    n = len(text)
    if n % 2 == 0:
        return text[n//2 - 1 : n//2 + 1]
    return text[n//2]

print(middle_character("hello"))
print(middle_character("test"))
