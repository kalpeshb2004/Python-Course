def replace_word(str,word):
    str = str.split(" ")
    result = []

    for x in str:
        if x == word:
            result.append("python")
        else:
            result.append(x)
    return " ".join(result)

print(replace_word("I love Java","Java"))