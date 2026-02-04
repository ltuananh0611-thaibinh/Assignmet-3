def acronym(phrase):
    result = ""
    for word in phrase.split():
        result += word[0].upper()
    return result


print(acronym("unidentified foreign object"))
print(acronym("central processing unit"))

