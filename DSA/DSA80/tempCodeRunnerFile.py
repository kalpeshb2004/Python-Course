def duplicate(str1):
    seen = set()
    result = []
    for i in str1:
        if i in seen and i not in result:
            seen = i
        result = i
    return "".join(result)
print(duplicate("programming"))